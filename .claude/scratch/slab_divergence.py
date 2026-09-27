"""Our Slab numbering against the wiki's own. Read-only.

Both claim to be the Picture Book's order, and they disagree on how many items
are in it at all, so this says which items one holds and the other does not, and
where the numbering parts company.
"""

from __future__ import annotations

import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def ask(tables: str, fields: str, where: str = "", order: str = "", limit: int = 2500):
    out, at = [], 0
    while True:
        got = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": tables,
            "fields": fields, "where": where, "order_by": order,
            "limit": "500", "offset": str(at),
        })
        rows = got.get("cargoquery", [])
        out += [one["title"] for one in rows]
        at += len(rows)
        if len(rows) < 500 or at >= limit:
            return out


ours = ask("ItemData", "Name,SlabOrder", where="SlabOrder >= 0", order="SlabOrder")
print(f"ours: {len(ours)} items in the Slab")

# The wiki's own table, whatever it is called.
got = WIKI._call({"action": "cargotables", "format": "json"})
names = [one["name"] for one in got.get("cargotables", [])] if isinstance(
    got.get("cargotables"), list) else list(got.get("cargotables", {}))
slabbish = [n for n in names if "slab" in n.lower()]
print(f"tables mentioning the slab: {slabbish}")

for table in slabbish:
    fields = WIKI._call({"action": "cargofields", "format": "json", "table": table})
    columns = list(fields.get("cargofields", {}))
    print(f"\n=== {table}: {columns}")
    pick = ",".join(columns[:3])
    theirs = ask(table, pick)
    print(f"  {len(theirs)} rows; first: {theirs[:2]}")
