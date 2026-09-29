"""W11: read back what stage 1 wrote and render the sandboxes, counting what they draw.

    python .claude/scratch/w11_check.py
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

OUT = pathlib.Path(".claude/scratch/w11_stage1")
SANDBOX = "User:BigCoight/sandbox/W11"
w = Wiki(DEFAULT_API)
ERRORS = re.compile(r'class="[^"]*(?:error|scribunto-error)[^"]*"[^>]*>(.{0,160})')


def render(title: str) -> tuple[str, dict]:
    got = w._call({"action": "parse", "format": "json", "page": title,
                   "prop": "text|limitreportdata|categories|images"})["parse"]
    limits = {one["name"]: one.get("0") for one in got.get("limitreportdata", [])}
    return got["text"]["*"], {"limits": limits, "categories": [c["*"] for c in got["categories"]],
                              "images": got["images"]}


def main() -> None:
    for path in sorted(OUT.iterdir()):
        title = {
            "Module_Area_data.json": "Module:Area/data.json",
            "Module_StarSigns_data.json": "Module:StarSigns/data.json",
        }.get(path.name)
        if title is None:
            continue
        live = w.read(title) or ""
        same = json.loads(live) == json.loads(path.read_text(encoding="utf-8"))
        print(f"{title}: {'reads back as sent' if same else 'DIFFERS'}")
    for title in ("Data:Area Notes", "Module:Area/sandbox", "Module:AreaMapDisplay/sandbox",
                  "Template:AreaSection/sandbox", "Template:Worldtable/row/sandbox", "Module:StarSigns/sandbox",
                  f"{SANDBOX} Worlds", f"{SANDBOX} Area links", f"{SANDBOX} Star Signs"):
        name = re.sub(r"[^\w.-]+", "_", title)
        sent = (OUT / name).read_text(encoding="utf-8")
        live = w.read(title) or ""
        print(f"{title}: {'reads back as sent' if live.strip() == sent.strip() else 'DIFFERS'}")
    for title in (f"{SANDBOX} Worlds", f"{SANDBOX} Area links", f"{SANDBOX} Star Signs", "Data:Area Notes",
                  "Star Signs", "Worlds"):
        html, info = render(title)
        print(f"\n{title}: errors {ERRORS.findall(html)[:3]}")
        print(f"  include size {info['limits'].get('limitreport-postexpandincludesize')}, "
              f"Lua {info['limits'].get('scribunto-limitreport-timeusage')}s, categories {info['categories']}")
        print(f"  headings {html.count('<h3 style=\"display:inline\">')}, area nodes "
              f"{html.count('World_Map_Area_Node')}, towns {html.count('World_Map_Town_Node')}, "
              f"constellations {len(re.findall(r'Constellation_A-[0-9]+\\.png', html))}, "
              f"sign icons {html.count('SignStar')}, red file links {html.count('class=\"new\" title=\"File:')}")
    got = w._call({"action": "cargoquery", "format": "json", "tables": "AreaData",
                   "fields": "_pageName=page", "limit": "500"})
    pages: dict[str, int] = {}
    for row in got["cargoquery"]:
        pages[row["title"]["page"]] = pages.get(row["title"]["page"], 0) + 1
    print(f"\nAreaData rows by page: {pages}")


if __name__ == "__main__":
    main()
