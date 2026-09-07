"""Every row of the wiki's source and used-in tables, saved locally.

Read-only. Cargo hands back 500 rows at a time, so each table is paged until it
stops giving new ones. Saved rather than held, because the comparison that
follows will be run many times and the wiki should be asked once.
"""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "../IdleonWikiBot4.0")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
HERE = pathlib.Path(__file__).parent
PAGE = 500

#: Each table and the fields to take. `_pageName` comes too: a manual row is
#: written on somebody's article and which one it is matters.
WANTED = {
    "ItemSources": "Item,SourcesList",
    "ExtraSourceData": "Item,Source,Link,SpecialText,Category,EventRules",
    "UsedinExtraData": "Icon,Item,Source,Amount,Type",
    "NormalDropTables": "DroppedItem,DropSource,DropRate,DropQuantity,Recipe,SpecialText",
    "RareDropTables": (
        "TableType,DropSourceEntity,DropItem,ItemType,RecipeTier,"
        "DropQuantity,DropRate,SpecialSource"
    ),
    "item_sources": "item,source_type,source",
}


def every_row(table: str, fields: str) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    at = 0
    while True:
        answer = WIKI._call(
            {
                "action": "cargoquery",
                "format": "json",
                "tables": table,
                # Cargo refuses an alias starting with an underscore, so the
                # page the row was stored from travels as `storedOn`.
                "fields": fields + ",_pageName=storedOn",
                "limit": str(PAGE),
                "offset": str(at),
            }
        )
        got = [one["title"] for one in answer.get("cargoquery", [])]
        rows.extend(got)
        if len(got) < PAGE:
            return rows
        at += PAGE


out = HERE / "wiki_tables"
out.mkdir(exist_ok=True)
for table, fields in WANTED.items():
    rows = every_row(table, fields)
    (out / f"{table}.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    print(f"  {table:20} {len(rows):>5} rows")
