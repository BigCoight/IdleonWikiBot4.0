"""Item pages the wiki has disambiguated, whose bare name is an item's.

{{ItemInfobox}} finds its item by the page's title, so a page called
`Snowman (Premium Helmet)` finds nothing while the item is called `Snowman`.
These pages have to name their item, or the bot has to publish the wiki's title.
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
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
pages = json.loads(pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8"))


def ask(fields: str):
    out, at = [], 0
    while True:
        got = WIKI._call({"action": "cargoquery", "format": "json",
                          "tables": "ItemData", "fields": fields,
                          "limit": "500", "offset": str(at)})
        rows = [one["title"] for one in got.get("cargoquery", [])]
        out += rows
        at += len(rows)
        if len(rows) < 500:
            return out


by_name: dict[str, list[dict]] = collections.defaultdict(list)
for one in ask("Name,InternalName,SlabOrder,Type"):
    by_name[H.unescape(one["Name"] or "")].append(one)

known = set(by_name)
orphans = [t for t in pages if t not in known]

print(f"{len(orphans)} pages whose title names no item\n")
print("those whose title is a name plus a bracketed qualifier:")
settled = 0
for title in sorted(orphans):
    found = re.match(r"^(.*?) \((.*)\)$", title)
    if not found:
        continue
    bare, said = found.group(1), found.group(2)
    rivals = by_name.get(bare, [])
    if not rivals:
        print(f"   {title:34} bare name {bare!r} is no item either")
        continue
    settled += 1
    which = [one for one in rivals if (one["Type"] or "").lower() == said.lower()]
    pick = (which or rivals)[0]
    print(f"   {title:34} -> {pick['InternalName']} "
          f"({len(rivals)} item{'s' if len(rivals) > 1 else ''} called {bare!r}"
          f"{', qualifier matches its Type' if which else ''})")
print(f"\n{settled} resolved by dropping the qualifier")

print("\nand the wiki's disambiguation against ours, over every item page:")
ours_disambiguated = sorted(n for n in known if re.search(r" \(.*\)$", n))
print(f"   we publish {len(ours_disambiguated)} disambiguated names: {ours_disambiguated[:8]}")
theirs = sorted(t for t in pages if re.search(r" \(.*\)$", t))
print(f"   the wiki has {len(theirs)} disambiguated page titles: {theirs[:8]}")
both = set(ours_disambiguated) & set(theirs)
print(f"   {len(both)} agree; {len(set(theirs) - set(ours_disambiguated))} are the wiki's alone")
