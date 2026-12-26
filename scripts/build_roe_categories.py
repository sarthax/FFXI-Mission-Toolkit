"""Build data/roe/categories.json: objective name -> RoE menu category and section, from FFXIclopedia.

Only headings and the first cell of each table row are kept (names and groupings, no article text).
The result is wiki-sourced grouping, not client or gameplay evidence.
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "roe" / "categories.json"
PAGES = {"Tutorial": "Tutorial", "Combat (Wide Area)": "Combat (Wide Area)", "Combat (Region)": "Combat (Region)",
         "Fishing (RoE)": "Fishing", "Crafting (RoE)": "Crafting", "Harvesting (RoE)": "Harvesting",
         "Content": "Content", "Achievements (RoE)": "Achievements", "Unity (RoE)": "Unity",
         "Vana'versary": "Vana'versary", "Other": "Other", "Limited-time Challenges": "Limited-time Challenges"}


def clean(text: str) -> str:
    text = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", text.replace("'''", "").replace("''", ""))
    return re.sub(r"\{\{[^}]*\}\}|<[^>]*>", "", text).strip()


def key(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def fetch(titles: list[str]) -> dict[str, str]:
    query = urllib.parse.urlencode({"action": "query", "format": "json", "redirects": 1, "prop": "revisions",
                                    "rvprop": "content", "rvslots": "main", "titles": "|".join(titles)})
    req = urllib.request.Request("https://ffxiclopedia.fandom.com/api.php?" + query,
                                 headers={"User-Agent": "wiki-reader/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        pages = json.load(resp)["query"]["pages"]
    return {p["title"]: p["revisions"][0]["slots"]["main"]["*"] for p in pages.values() if "revisions" in p}


def names(text: str):
    section, prev = "", ""
    for line in text.splitlines():
        head = re.match(r"^(={2,4})\s*(.*?)\s*\1\s*$", line)
        if head:
            if len(head.group(1)) == 2:
                section = clean(head.group(2))
            else:
                yield clean(head.group(2)), section
        elif prev.startswith("|-") and line.startswith("|"):
            cell = re.sub(r"^[^\[|]*=[^|]*\|", "", line[1:].split("||")[0])
            yield clean(cell), section
        prev = line


def main() -> None:
    text = fetch(list(PAGES))
    out: dict[str, list[str]] = {}
    for page, category in PAGES.items():
        for name, section in names(text.get(page, "")):
            if key(name) and len(name) < 60:
                out.setdefault(key(name), [category, section])
    OUT.write_text(json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"{len(out)} names -> {OUT}")


if __name__ == "__main__":
    main()
