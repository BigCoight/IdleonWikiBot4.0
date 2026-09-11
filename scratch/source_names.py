"""How many of our source names are pages the wiki actually has.

The sources section draws `[[SourceName]]` per row, so a name that is not a page
is a red link where the hand-written table has a blue one. Read-only.
"""

from __future__ import annotations

import collections
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
BATCH = 50

names: collections.Counter[str] = collections.Counter()
kinds: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
at = 0
while True:
    got = WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "ItemSourceData",
        "fields": "SourceName,Kind", "limit": "500", "offset": str(at),
    }).get("cargoquery", [])
    if not got:
        break
    for one in got:
        name = (one["title"]["SourceName"] or "").strip()
        if name:
            names[name] += 1
            kinds[name][one["title"]["Kind"]] += 1
    at += len(got)

print(f"{sum(names.values()):,} source rows carry a name, {len(names):,} distinct")

wanted = sorted(names)
exists: dict[str, bool] = {}
for start in range(0, len(wanted), BATCH):
    chunk = wanted[start : start + BATCH]
    query = WIKI._call({
        "action": "query", "format": "json", "prop": "info",
        "titles": "|".join(chunk),
    })["query"]
    back = {one["to"]: one["from"] for one in query.get("normalized", [])}
    for page in query["pages"].values():
        title = page["title"]
        exists[back.get(title, title)] = "missing" not in page

have = [one for one in wanted if exists.get(one)]
gone = [one for one in wanted if not exists.get(one)]
print(f"  names that are a page : {len(have):,}")
print(f"  names that are NOT    : {len(gone):,}")
print(f"  rows behind those     : {sum(names[one] for one in gone):,} of {sum(names.values()):,}")
print()
by_kind: collections.Counter[str] = collections.Counter()
for one in gone:
    for kind, count in kinds[one].items():
        by_kind[kind] += count
print("rows with an unlinkable name, by kind:")
for kind, count in by_kind.most_common():
    print(f"    {kind:14} {count:6,}")
print()
print("the twenty most common names that are not pages:")
for one, count in sorted(((one, names[one]) for one in gone), key=lambda x: -x[1])[:20]:
    print(f"    {count:5,}  {one}")
