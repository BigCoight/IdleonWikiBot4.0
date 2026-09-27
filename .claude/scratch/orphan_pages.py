"""Item pages the game no longer has an item for, and whether a page whose item
is outside the Slab still resolves. Read-only.

{{ItemInfobox}} finds its item by the page's title. A page the game has dropped
has nothing to find, and would carry the module's error instead of a box.
"""

from __future__ import annotations

import html as H
import json
import pathlib
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from infobox import read  # noqa: E402

WIKI = Wiki(DEFAULT_API)
pages = json.loads(pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8"))


def ask(fields: str, where: str = ""):
    out, at = [], 0
    while True:
        got = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": "ItemData",
            "fields": fields, "where": where, "limit": "500", "offset": str(at),
        })
        rows = [one["title"] for one in got.get("cargoquery", [])]
        out += rows
        at += len(rows)
        if len(rows) < 500:
            return out


items = ask("Name,SlabOrder")
known = {H.unescape(one["Name"] or "") for one in items}
in_slab = {H.unescape(one["Name"] or "") for one in items if one["SlabOrder"] is not None}

titles = sorted(pages)
orphans = [t for t in titles if t not in known]
outside = [t for t in titles if t in known and t not in in_slab]

print(f"{len(titles)} item pages on the wiki")
print(f"  {len(titles) - len(orphans):>5} have an item in ItemData")
print(f"  {len(orphans):>5} have none -- the game has dropped them")
print(f"  {len(outside):>5} have an item that is not in the Slab")
print()
print("pages with no item at all:")
for title in orphans:
    print(f"   {title}")

print("\nDoes a page whose item is outside the Slab still draw a box?")
for title in outside[:6]:
    html = WIKI._call({"action": "parse", "format": "json", "title": title,
                       "text": "{{ItemInfobox}}", "contentmodel": "wikitext",
                       "prop": "text"}, post=True)["parse"]["text"]["*"]
    got, rows = read(html)
    problem = "scribunto-error" in html or 'class="error"' in html
    print(f"   {title:34} {'ERROR' if problem else f'box drawn, {len(rows)} rows'}")
