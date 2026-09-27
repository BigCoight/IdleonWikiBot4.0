"""How many datarow calls would change meaning if they were moved.

``Source`` and ``Link`` both default to ``{{PAGENAME}}``, so a call written on
`Gem Shop` and left bare says its source is the Gem Shop. Move it to the item's
own page and the same call says the item comes from itself. Any call relying on
either default has to have it written in before it can move. Read-only.
"""

from __future__ import annotations

import collections
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import item_page  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

#: The parameters that default to the page the call sits on.
FROM_PAGE = ("source", "link")


def calls_in(text: str) -> list[str]:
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

total = 0
bare: collections.Counter[str] = collections.Counter()
both = 0
example: dict[str, str] = {}
for one in sorted(carriers, key=lambda o: o["title"]):
    title = one["title"]
    text = WIKI.read(title)
    if text is None:
        continue
    for call in calls_in(text):
        total += 1
        missing = [name for name in FROM_PAGE
                   if not item_page.parameter(call, name)]
        for name in missing:
            bare[name] += 1
        if len(missing) == len(FROM_PAGE):
            both += 1
        if missing and title not in example:
            example[title] = call
print(f"{total} calls\n")
for name in FROM_PAGE:
    print(f"   {bare[name]:>5} leave {name}= out, so it means the page they sit on")
print(f"   {both:>5} leave both out")
print(f"\n{total - len(example)} pages write them in; "
      f"{len(example)} pages have at least one bare call\n")
for title, call in list(example.items())[:5]:
    print(f"   on [[{title}]]: {' '.join(call.split())[:130]}")
