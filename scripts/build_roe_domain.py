"""Build data/roe/catalog.json for the Records of Eminence test tracker.

    python scripts/build_roe_domain.py --server <DSP checkout> --lsb <LandSandBoat checkout> --dat <ROM/307/16.DAT>

Objective ids, titles, goals and rewards come from the client's objective table (descriptions are
not copied). Categories come from the section comments in LandSandBoat's roe_records.lua, then from
data/roe/categories.json (build_roe_categories.py), then from the objective name. "in_server"
and the sparks shop come from the DSP checkout. Re-running never touches plan.json or results.json.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import struct
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "roe" / "catalog.json"
CATEGORIES = OUT.with_name("categories.json")
RECORD = 3072
NANTOTO = {386, 387, 388, 527, 528, 529, 530, 531, 532, 701, 926, 927, 928, 929, 930}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def client_objectives(dat: Path) -> dict[int, dict]:
    data = dat.read_bytes().translate(bytes(((x << 3) | (x >> 5)) & 0xFF for x in range(256)))
    out = {}
    for i in range(1, len(data) // RECORD):
        rec = data[i * RECORD:(i + 1) * RECORD]
        head = struct.unpack("<8I", rec[:32])
        name = rec[112:240].split(b"\0")[0].decode("latin1").strip()
        if head[0] & 0xFFF != i or not name or name == ".":  # "." marks an unused slot
            continue
        out[i] = {"id": i, "name": name, "repeatable": bool(head[2] & 1), "goal": head[3],
                  "sparks": head[4], "exp": head[5], "accolades": head[7]}
    return out


def lsb_categories(lsb: Path) -> dict[int, str]:
    out, section = {}, ""
    for line in read(lsb / "scripts" / "globals" / "roe_records.lua").splitlines():
        m = re.match(r"    -- ([A-Z][^.:]*?(?:: General)?(?: \(.*\))?(?: ->.*| - .*| [0-9]+)?)\s*$", line)
        if m:
            section = m.group(1)
            continue
        m = re.match(r"    \[\s*(\d+)\s*\]\s*=", line)
        if m:
            out[int(m.group(1))] = section or "Uncategorised"
    return out


def server_records(server: Path) -> set[int]:
    path = server / "scripts" / "globals" / "roe_records.lua"
    return {int(x) for x in re.findall(r"^\s*\[\s*(\d+)\s*\]\s*=\s*\{", read(path), re.M)}


def server_shop(server: Path) -> list[dict]:
    text = read(server / "scripts" / "globals" / "sparkshop.lua")
    text = text[text.index("local optionToItem"):text.index("local ammoCost")]
    rows, page = [], None
    for line in text.splitlines():
        m = re.match(r"\s*\[(\d+)\] =\s*$", line)
        if m:
            page = int(m.group(1))
        m = re.match(r"\s*\[\s*(\d+)\] = \{ cost =\s*(\d+), id =\s*(\d+)(?:, stack = (\d+))? \},(?:\s*-- (.*))?", line)
        if m and page is not None:
            rows.append({"page": page, "line": int(m.group(1)), "item": int(m.group(3)), "cost": int(m.group(2)),
                         "stack": int(m.group(4) or 1), "name": (m.group(5) or "").strip()})
    return rows


MENU = ["Tutorial", "Combat (Wide Area)", "Combat (Region)", "Fishing", "Crafting", "Harvesting", "Content",
        "Achievements", "Unity", "Vana'versary", "Other", "Limited-time Challenges"]
# Name patterns for rows neither LandSandBoat nor the wiki pages name. Inferred, and labelled so.
NAME_RULES = [(r"\(UC\)", "Unity"), (r"\(W\)|\(M\)|\(Daily\)", "Limited-time Challenges"),
              (r"^Harvesting:", "Harvesting"), (r"^Conflict:|^Region:", "Combat (Region)"),
              (r"^Subjugation:|Reives:", "Content"), (r"^Reel |^Fish", "Fishing"), (r"^Escutcheon", "Crafting"),
              (r"^Level Cap|^Obtain Job|^Fame:|^Mog |Alter Ego", "Tutorial")]


def categorise(i: int, name: str, lsb: dict[int, str], wiki: dict) -> tuple[str, str, str]:
    """Return (menu category, section, where that came from)."""
    if i in NANTOTO:
        return "Other", "Nantoto quests", "tracker"
    if i in lsb:
        section = lsb[i]
        for label, menu in [("Unity", "Unity"), ("Timed Records", "Limited-time Challenges")] + [(m, m) for m in MENU]:
            if section.startswith(label):
                return menu, section[len(label):].strip(" ->:()"), "LandSandBoat"
    for candidate in (name, name.split(": ", 1)[-1]):
        hit = wiki.get(re.sub(r"[^a-z0-9]", "", candidate.lower()))
        if hit:
            return hit[0], hit[1], "wiki"
    for pattern, menu in NAME_RULES:
        if re.search(pattern, name):
            return menu, "", "name"
    return "Unsorted", "", "none"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--server", type=Path, required=True)
    ap.add_argument("--lsb", type=Path, required=True)
    ap.add_argument("--dat", type=Path, required=True)
    a = ap.parse_args()

    objectives = client_objectives(a.dat)
    categories = lsb_categories(a.lsb)
    built = server_records(a.server)
    wiki = json.loads(CATEGORIES.read_text(encoding="utf-8")) if CATEGORIES.exists() else {}
    for i, row in objectives.items():
        row["category"], row["section"], row["category_source"] = categorise(i, row["name"], categories, wiki)
        row["in_server"] = i in built
    shop = server_shop(a.server)
    pages = dict(re.findall(r"^    \[(\d+)\] = -- (.+?)\s*$", read(a.lsb / "scripts" / "globals" / "sparkshop.lua"), re.M))
    for row in shop:
        row["page_name"] = pages.get(str(row["page"]), "")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"generated": datetime.date.today().isoformat(),
                               "objectives": [objectives[i] for i in sorted(objectives)],
                               "rewards": shop}, indent=0, ensure_ascii=False), encoding="utf-8", newline="\n")
    print("objectives", len(objectives), "in server", len(built & set(objectives)), "rewards", len(shop))


if __name__ == "__main__":
    main()
