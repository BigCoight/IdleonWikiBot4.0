"""W11 Part B, Form 2: the star charts and the constellation maps on Star Signs.

- Module:StarSigns/data.json: each chart's cosmos icon size (Hydron's and
  Seraph's are 46 x 42); refused if anything else differs from the live page.
- Module:StarSigns: gains `chart`, the chart drawn from data.
- Star Signs: each tab's hand-badged picture becomes the drawn chart, and the
  Constellations section gains a tab per world, its constellations on its map.

The pictures go up first, through wiki-files. Every page is built on its live
text under a revision guard.

    python .claude/scratch/w11_partb.py          dry run; diff to .claude/scratch/area_diffs/partb.diff
    python .claude/scratch/w11_partb.py --go     write
"""

from __future__ import annotations

import difflib
import json
import pathlib
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects import star_signs  # noqa: E402
from idleonwikibot.repos.overrides import worlds  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

DIFFS = pathlib.Path(".claude/scratch/area_diffs")
CHARTS = {"Cronuschart.png": "Chronus", "Hydronchart.png": "Hydron", "Seraphchart.png": "Seraph"}
#: The line the constellation maps follow, in the Constellations section.
AFTER = "Note: For a more exact location of each constellation, click the name of the constellation.\n"
w = Wiki(DEFAULT_API)


def revision(title: str) -> dict:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def star_signs_page(live: str) -> str:
    new = live
    for picture, chart in CHARTS.items():
        old = f"[[File:{picture}]]"
        if new.count(old) != 1:
            raise SystemExit(f"{old} is not on Star Signs once")
        new = new.replace(old, f"{{{{#invoke:StarSigns|chart|chart={chart}}}}}")
    if new.count(AFTER) != 1:
        raise SystemExit("the Constellations note is not on Star Signs once")
    tabs = "\n|-|".join(
        f"{name}={{{{#invoke:AreaMapDisplay|map|World={number}|constellations=1}}}}"
        for number, name in enumerate(worlds()[:6], start=1)
    )
    return new.replace(AFTER, AFTER + "<tabber>\n" + tabs + "\n</tabber>\n")


def main() -> None:
    source = Source.for_version(Version("1.22", pathlib.Path("generated/sections")))
    data_new = star_signs.star_signs_data(source, "1.22").text
    data_live = w.read("Module:StarSigns/data.json") or "{}"
    old, new = json.loads(data_live), json.loads(data_new)
    changed = [one["chart"] for one, was in zip(new["charts"], old["charts"], strict=True) if one != was]
    if {k: v for k, v in new.items() if k != "charts"} != {k: v for k, v in old.items() if k != "charts"} or any(
        {k: v for k, v in one.items() if k not in ("cosmosWidth", "cosmosHeight")}
        != {k: v for k, v in was.items() if k not in ("cosmosWidth", "cosmosHeight")}
        for one, was in zip(new["charts"], old["charts"], strict=True)
    ):
        raise SystemExit("Module:StarSigns/data.json differs beyond the cosmos icon sizes")
    module = pathlib.Path("wiki/Module_StarSigns.lua").read_text(encoding="utf-8")
    page_live = w.read("Star Signs") or ""
    page = star_signs_page(page_live)
    pages = [
        ("Module:StarSigns/data.json", data_live, data_new, "json",
         "Star signs: each chart's cosmos icon size (W11)"),
        ("Module:StarSigns", w.read("Module:StarSigns") or "", module, "",
         "W11: chart=, each chart drawn from the data as the game's star chart draws it"),
        ("Star Signs", page_live, page, "",
         "The star charts and the constellations drawn from the game's data (Module:StarSigns, Module:AreaMapDisplay)"),
    ]
    bases = {title: revision(title) for title, *_ in pages}
    DIFFS.mkdir(parents=True, exist_ok=True)
    diff = []
    for title, live, text, _, _ in pages:
        diff += difflib.unified_diff(live.splitlines(True), text.splitlines(True), f"{title} (live)", f"{title} (new)")
        base = bases[title]
        print(f"{title}: revision {base['revid']} by {base['user']}, {len(text.encode()):,} bytes")
    print(f"data page: cosmos icon sizes change for {changed}")
    (DIFFS / "partb.diff").write_text("".join(diff), encoding="utf-8")
    print(f"diff: {DIFFS / 'partb.diff'}")
    if "--go" not in sys.argv:
        return
    w.log_in(*upload.credentials(None, None))
    for title, _, text, model, summary in pages:
        if revision(title)["revid"] != bases[title]["revid"]:
            raise SystemExit(f"{title} moved since it was read; stopped")
        w.edit(title, text, summary, content_model=model)
        print(f"saved {title}")


if __name__ == "__main__":
    main()
