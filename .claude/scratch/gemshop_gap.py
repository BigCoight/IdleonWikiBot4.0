"""The 24 items the wiki says the Gem Shop sells and we produce no source for.

The route exists and yields 110 sources, so this is a bug with a cause rather
than an absence. The question is which: the row is not in `GemShopRepo`, or it
is and something drops it on the way out.
"""

from __future__ import annotations

import html
import json
import pathlib
import re

HERE = pathlib.Path(__file__).parent / "wiki_tables"
REPO = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/exported/1.21/repo"
)


def load(path): return json.loads(path.read_text(encoding="utf-8"))


def tidy(name):
    name = html.unescape(name or "").replace("\u2019", "'")
    return re.sub(r"\s+", " ", name).strip().casefold()


sources = load(REPO / "Item/Sources/SourceRepo.json")
items = load(REPO / "Item/ItemRepo.json")
gems = load(REPO / "Misc/GemShopRepo.json")

with_sources = {tidy(one["displayName"]) for one in sources.values() if one.get("displayName")}
#: internal name -> display name, for every item the game ships
named = {key: str(one.get("displayName") or "") for key, one in items.items()}
by_display = {tidy(v): k for k, v in named.items() if v}

blob = {tidy(one["Item"]): html.unescape(one["SourcesList"] or "")
        for one in load(HERE / "ItemSources.json")}

#: the gap rows the wiki attributes to the Gem Shop
gap = sorted(k for k, v in blob.items()
             if k not in with_sources and "[[Gem Shop" in v)
print(f"{len(gap)} items the wiki sources to the Gem Shop and we do not\n")

#: what GemShopRepo actually holds, by the item it names
stocked = {}
for key, row in gems.items():
    item = str(row.get("item") or "")
    if item:
        stocked.setdefault(item, []).append(row)
print(f"GemShopRepo names {len(stocked)} distinct items across {len(gems)} rows\n")

in_repo = absent = 0
for one in gap:
    key = by_display.get(one)
    where = stocked.get(key or "")
    if where:
        in_repo += 1
        row = where[0]
        print(f"  IN REPO  {one:34} key={key:22} shopName={row.get('shopName')!r}")
    else:
        absent += 1
        print(f'  ABSENT   {one:34} key={key or "(no item key)"}')
print(f"\n{in_repo} are in GemShopRepo already, {absent} are not there at all")
