"""Where every {{Sources/datarow}} call lives, and which item it is about.

The calls are spread over hub pages -- Obols, Random Events, a shopkeeper --
rather than the item pages they describe. This says how many there are, which
items they name, and whether those items have a page to move the call to.
Read-only.
"""

from __future__ import annotations

import collections
import html as H
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import item_page  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def calls_in(text: str) -> list[str]:
    """Every {{Sources/datarow}} call in a page, whole."""
    out, at = [], 0
    while True:
        at = text.find(item_page.DATAROW, at)
        if at < 0:
            return out
        end = item_page.closes_at(text, at)
        out.append(text[at:end])
        at = end


carriers = WIKI._call({"action": "query", "format": "json", "list": "embeddedin",
                       "eititle": "Template:Sources/datarow", "einamespace": "0",
                       "eilimit": "500"})["query"]["embeddedin"]
titles = sorted(one["title"] for one in carriers)

items = set()
at = 0
while True:
    got = WIKI._call({"action": "cargoquery", "format": "json", "tables": "ItemData",
                      "fields": "Name", "limit": "500", "offset": str(at)})
    rows = [one["title"] for one in got.get("cargoquery", [])]
    items |= {H.unescape(one["Name"] or "") for one in rows}
    at += len(rows)
    if len(rows) < 500:
        break

pages = set(json.loads(
    pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8")))

found: dict[str, list[tuple[str, str]]] = collections.defaultdict(list)
where: collections.Counter[str] = collections.Counter()
total = 0
for title in titles:
    text = WIKI.read(title)
    if text is None:
        continue
    for call in calls_in(text):
        total += 1
        item = item_page.parameter(call, "item")
        where[title] += 1
        found[item].append((title, call))

print(f"{total} {{{{Sources/datarow}}}} calls over {len(titles)} pages, "
      f"naming {len(found)} items\n")
print("where they live:")
for title, count in where.most_common():
    kind = "an item page" if title in pages else "not an item page"
    print(f"   {count:>4}  {title:28} ({kind})")

named = [one for one in found if one]
have_page = [one for one in named if one in pages]
no_page = [one for one in named if one not in pages]
print(f"\nof the {len(found)} items named:")
print(f"   {len(have_page):>4} have an item page to move the call to")
print(f"   {len(no_page):>4} have none")
print(f"   {len(found) - len(named):>4} calls name no item at all")
if no_page:
    print(f"\n   named but no page: {sorted(no_page)[:12]}")

on_own = sum(1 for item, calls in found.items()
             for page, _ in calls if page == item)
print(f"\n{on_own} of {total} calls already sit on the page of the item they name")
