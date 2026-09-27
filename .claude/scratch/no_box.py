"""The pages where one side draws no infobox at all. Read-only."""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402
from infobox import read  # noqa: E402

WIKI = Wiki(DEFAULT_API)
picks = json.loads(pathlib.Path(".claude/scratch/type_pages.json").read_text(encoding="utf-8"))

for one in [p for p in picks if p.get("live")]:
    title = one["name"]
    try:
        live = WIKI._call({"action": "parse", "format": "json", "page": title,
                           "prop": "text"})["parse"]["text"]["*"]
        ours = WIKI._call({"action": "parse", "format": "json", "title": title,
                           "text": "{{ItemInfobox}}", "contentmodel": "wikitext",
                           "prop": "text"}, post=True)["parse"]["text"]["*"]
    except WikiError as error:
        print(f"{title}: could not read ({error})")
        continue
    _, mine = read(ours)
    _, theirs = read(live)
    if mine and theirs:
        continue
    said = "ours drew no box" if not mine else "article has no infobox"
    print(f"\n=== {title}: {said}  (internal {one.get('internal')})")
    if not mine:
        body = ours[ours.find("mw-parser-output"):][:300]
        print(f"    ours rendered: {body[:220]}")
