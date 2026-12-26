import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from workbench.domains import roe  # noqa: E402


def test_overview_keys_are_unique_and_statuses_valid():
    d = roe.overview()
    rows = [s for t in d["tests"] for s in t["steps"]] + d["npcs"] + d["objectives"]
    keys = [r["key"] for r in rows]
    assert keys and len(keys) == len(set(keys))
    assert all(r["status"] in roe.STATES for r in rows + d["rewards"])
    assert all(t["status"] in roe.STATES for t in d["tests"])


def test_every_recorded_result_points_at_a_known_item():
    d = roe.overview()
    rows = [s for t in d["tests"] for s in t["steps"]] + d["npcs"] + d["objectives"] + d["rewards"]
    assert set(roe._results()["results"]) <= {r["key"] for r in rows}


def test_quests_point_at_tests_and_earlier_quests():
    d = roe.overview()
    ids = {q["id"] for q in d["quests"]}
    assert len(ids) == len(d["quests"])
    assert all(set(q["after"]) <= ids and q["status"] in roe.STATES and q["total"] for q in d["quests"])


def test_objectives_are_named_and_categorised():
    rows = roe.overview()["objectives"]
    assert all(o["name"] != "." and o["category"] for o in rows)


def test_rollup():
    assert roe.rollup(["pass", "pass"]) == "pass"
    assert roe.rollup(["pass", "untested"]) == "partial"
    assert roe.rollup(["pass", "fail"]) == "fail"
    assert roe.rollup(["untested", "blocked"]) == "blocked"
    assert roe.rollup(["not_built", "not_built"]) == "not_built"


def test_mark_and_log_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setattr(roe, "RESULTS", tmp_path / "results.json")
    roe.mark("step:menu:drop", "fail", "n")
    roe.add_log("resume here")
    d = roe.overview()
    step = next(s for t in d["tests"] for s in t["steps"] if s["key"] == "step:menu:drop")
    assert (step["status"], step["note"]) == ("fail", "n")
    assert d["log"][-1]["text"] == "resume here"
    with pytest.raises(ValueError):
        roe.mark("step:menu:drop", "bogus")
    with pytest.raises(KeyError):
        roe.mark("step:menu:nope", "pass")


def test_damaged_results_file_is_not_overwritten(tmp_path, monkeypatch):
    p = tmp_path / "results.json"
    p.write_text("{broken", encoding="utf-8")
    monkeypatch.setattr(roe, "RESULTS", p)
    with pytest.raises(ValueError):
        roe.add_log("x")
    assert p.read_text(encoding="utf-8") == "{broken"
