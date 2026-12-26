"""Records of Eminence test tracker: merges data/roe/plan.json (curated tests and NPCs) and
catalog.json (built by scripts/build_roe_domain.py) with the statuses recorded in results.json.
Writes are limited to results.json."""
from __future__ import annotations

import datetime
import json
import os
import threading

from workbench.runtime.paths import REPO_ROOT

DIR = REPO_ROOT / "data" / "roe"
CATALOG = DIR / "catalog.json"
PLAN = DIR / "plan.json"
RESULTS = DIR / "results.json"
STATES = ("untested", "pass", "partial", "fail", "blocked", "not_built")
KINDS = ("step", "objective", "reward", "npc")
_LOCK = threading.Lock()


def _read(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default
    # a damaged file must fail loudly, or the next save would erase recorded results


def _results() -> dict:
    d = _read(RESULTS, {})
    d.setdefault("results", {})
    d.setdefault("log", [])
    return d


def _write(d: dict) -> None:
    tmp = RESULTS.with_suffix(".tmp")
    tmp.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    os.replace(tmp, RESULTS)


def rollup(statuses: list[str]) -> str:
    """Status of a test from the statuses of its steps."""
    if "fail" in statuses:
        return "fail"
    if "blocked" in statuses:
        return "blocked"
    for same in ("pass", "not_built", "untested"):
        if all(s == same for s in statuses):
            return same
    return "partial" if "pass" in statuses or "partial" in statuses else "untested"


def _apply(row: dict, mark: dict | None, built: bool) -> None:
    mark = mark or {}
    row["status"] = mark.get("status") or ("untested" if built else "not_built")
    for k in ("note", "by", "updated"):
        row[k] = mark.get(k, row.get(k, "") if k == "note" else "")


def _count(rows) -> dict:
    out = dict.fromkeys(STATES, 0)
    for r in rows:
        out[r["status"]] += 1
    return out


def overview() -> dict:
    plan = _read(PLAN, {"tests": [], "npcs": [], "references": []})
    cat = _read(CATALOG, {"generated": None, "objectives": [], "rewards": []})
    saved = _results()
    marks = saved["results"]
    for t in plan["tests"]:
        for s in t["steps"]:
            s["key"] = "step:%s:%s" % (t["id"], s["id"])
            _apply(s, marks.get(s["key"]), t["built"])
        t["status"] = rollup([s["status"] for s in t["steps"]])
    by_id = {t["id"]: t for t in plan["tests"]}
    for q in plan.get("quests", []):
        steps = [s["status"] for i in q["tests"] for s in by_id[i]["steps"]]
        q["status"] = rollup(steps)
        q["passed"], q["total"] = steps.count("pass"), len(steps)
    for n in plan["npcs"]:
        n["key"] = "npc:%s" % n["id"]
        _apply(n, marks.get(n["key"]), n["built"])
    for o in cat["objectives"]:
        o["key"] = "objective:%d" % o["id"]
        _apply(o, marks.get(o["key"]), o["in_server"])
    for r in cat["rewards"]:
        r["key"] = "reward:%d" % r["item"]
        _apply(r, marks.get(r["key"]), True)
    return {
        "states": list(STATES),
        "generated": cat.get("generated"),
        "quests": plan.get("quests", []),
        "tests": plan["tests"],
        "npcs": plan["npcs"],
        "references": plan["references"],
        "objectives": cat["objectives"],
        "rewards": cat["rewards"],
        "log": saved["log"],
        "counts": {
            "steps": _count([s for t in plan["tests"] for s in t["steps"]]),
            "objectives": _count(cat["objectives"]),
            "rewards": _count(cat["rewards"]),
        },
    }


def _known(key: str) -> bool:
    d = overview()
    rows = [s for t in d["tests"] for s in t["steps"]] + d["npcs"] + d["objectives"] + d["rewards"]
    return any(r["key"] == key for r in rows)


def mark(key: str, status: str, note: str = "", by: str = "") -> dict:
    """Record a status for one step, objective, reward or NPC."""
    if status not in STATES:
        raise ValueError("status must be one of " + ", ".join(STATES))
    if key.split(":", 1)[0] not in KINDS or not _known(key):
        raise KeyError("unknown item " + key)
    with _LOCK:
        d = _results()
        entry = {"status": status, "note": str(note)[:500], "by": str(by)[:40] or "owner",
                 "updated": datetime.date.today().isoformat()}
        d["results"][key] = entry
        _write(d)
    return entry


def add_log(text: str) -> dict:
    """Append a dated resume note."""
    text = str(text).strip()[:2000]
    if not text:
        raise ValueError("note is empty")
    with _LOCK:
        d = _results()
        entry = {"date": datetime.date.today().isoformat(), "text": text}
        d["log"].append(entry)
        _write(d)
    return entry
