"""Per kind, is a use's reference a wiki page. Read-only."""

from __future__ import annotations

import collections
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
BATCH = 50


def pull(tables: str, fields: str, **kw: str) -> list[dict[str, str]]:
    rows, at = [], 0
    while True:
        got = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": tables,
            "fields": fields, "limit": "500", "offset": str(at), **kw,
        }).get("cargoquery", [])
        if not got:
            break
        rows += [one["title"] for one in got]
        at += len(got)
    return rows


names = {one["InternalName"]: one["Name"]
         for one in pull("ItemData", "InternalName,Name")}
rows = pull("ItemUses", "Item,Kind,Reference,Quantity")

#: What a row would be labelled by: the item's name for a recipe, because the
#: reference is an internal name there, and the reference itself otherwise.
def shown(one: dict[str, str]) -> str:
    got = (one["Reference"] or "").strip()
    if one["Kind"] == "Recipe":
        return names.get(got, got)
    return got


wanted = sorted({shown(one) for one in rows if shown(one) and len(shown(one)) < 250})
exists: dict[str, bool] = {}
for start in range(0, len(wanted), BATCH):
    query = WIKI._call({
        "action": "query", "format": "json", "prop": "info",
        "titles": "|".join(wanted[start : start + BATCH]),
    })["query"]
    back = {one["to"]: one["from"] for one in query.get("normalized", [])}
    for page in query["pages"].values():
        title = page["title"]
        exists[back.get(title, title)] = "missing" not in page

tally: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
for one in rows:
    tally[one["Kind"]]["rows"] += 1
    if exists.get(shown(one)):
        tally[one["Kind"]]["is a page"] += 1

print(f"{len(rows):,} use rows, {len(wanted):,} distinct labels\n")
print(f"{'kind':12} {'rows':>6} {'is a page':>10}")
for kind, counts in sorted(tally.items(), key=lambda x: -x[1]["rows"]):
    print(f"{kind:12} {counts['rows']:6,} {counts['is a page']:10,}")
print("\nexamples that are not pages:")
seen = {one["Kind"]: shown(one) for one in rows if not exists.get(shown(one))}
for kind, one in sorted(seen.items()):
    print(f"    {kind:12} {one!r}")
