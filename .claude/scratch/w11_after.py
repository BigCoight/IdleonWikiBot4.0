"""W11 after stage 2: render the Worlds page and a sample of {{Area}} pages, count what they draw.

    python .claude/scratch/w11_after.py
"""

from __future__ import annotations

import re
import sys

sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch")
import w11_check  # noqa: E402

w = w11_check.w


def embedded(title: str) -> list[str]:
    out, cont = [], {}
    while True:
        got = w._call({"action": "query", "format": "json", "list": "embeddedin", "eititle": title,
                       "eilimit": "500", **cont})
        out += [one["title"] for one in got["query"]["embeddedin"]]
        if "continue" not in got:
            return out
        cont = {"eicontinue": got["continue"]["eicontinue"]}


def main() -> None:
    html, info = w11_check.render("Worlds")
    print(f"Worlds: errors {w11_check.ERRORS.findall(html)[:3]}, Lua {info['limits'].get('scribunto-limitreport-timeusage')}s, "
          f"include size {info['limits'].get('limitreport-postexpandincludesize')}, headings "
          f"{html.count('<h3 style=\"display:inline\">')}, maps {len(re.findall(r'id=\"[^\"]*_World_Map\"', html))}, "
          f"nodes {html.count('World_Map_Area_Node') + html.count('World_Map_Town_Node')}, "
          f"labels {html.count('class=\"areamap-label')}")
    got = w._call({"action": "cargoquery", "format": "json", "tables": "AreaData",
                   "fields": "_pageName=page", "limit": "500"})
    print(f"AreaData rows: {len(got['cargoquery'])}")
    members = w._call({"action": "query", "format": "json", "list": "categorymembers",
                       "cmtitle": "Category:Error Template Area", "cmlimit": "500"})["query"]["categorymembers"]
    print(f"Category:Error Template Area: {len(members)} pages")
    pages = sorted(set(embedded("Module:Area")))
    sample = [one for one in pages if ":" not in one][::max(1, len(pages) // 20)][:20]
    bad = 0
    for title in sample:
        html, info = w11_check.render(title)
        errors = w11_check.ERRORS.findall(html)
        links = len(re.findall(r'class="simple-tooltip', html))
        bad += bool(errors)
        print(f"  {title}: {links} area links, errors {errors[:2]}")
    print(f"sample: {len(sample)} pages, {bad} with errors")


if __name__ == "__main__":
    main()
