"""Which item pages cannot resolve themselves, and so must name their item.

{{ItemInfobox}} finds the item by the page's title and settles a shared title on
the Slab. Where a title is shared and none of the candidates is in the Slab,
nothing chooses, and the page has to pass the internal name.
"""

from __future__ import annotations

import collections
import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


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


items = ask("Name,InternalName,SlabOrder")
by_name: dict[str, list[dict]] = collections.defaultdict(list)
for one in items:
    by_name[one["Name"]].append(one)

pages = set(json.loads(
    pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8")))

shared = {n: v for n, v in by_name.items() if len(v) > 1}
in_slab = {n: [o for o in v if o["SlabOrder"] is not None] for n, v in shared.items()}

settled = [n for n, v in in_slab.items() if len(v) == 1]
unsettled = [n for n, v in in_slab.items() if len(v) != 1]

print(f"{len(items)} items, {len(by_name)} distinct names")
print(f"{len(shared)} names shared by more than one item")
print(f"  {len(settled)} settled by the Slab (exactly one candidate is in it)")
print(f"  {len(unsettled)} not settled")
print()
needs = sorted(n for n in unsettled if n in pages)
print(f"of the unsettled, {len(needs)} have an article and so must pass the name:")
for name in needs:
    which = [o["InternalName"] for o in shared[name]]
    print(f"   {name:34} {which}")
two = [n for n, v in in_slab.items() if len(v) > 1]
print(f"\nnames with two or more candidates in the Slab: {len(two)} {two[:5]}")
