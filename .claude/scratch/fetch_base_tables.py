"""The wiki's four item families, saved locally.

`ItemSources` covers Items, Cards, Stamps and Fishing between them, so telling
those four apart is what turns "570 unmatched" into an answer.
"""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "../IdleonWikiBot4.0")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
OUT = pathlib.Path(__file__).parent / "wiki_tables"
PAGE = 500

WANTED = {
    "Items": "_pageName=name,Type,SellPrice",
    "Cards": "_pageName=name",
    "Stamps": "_pageName=name",
    "Fishing_Accessories": "_pageName=name",
}

for table, fields in WANTED.items():
    rows, at = [], 0
    while True:
        answer = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": table,
            "fields": fields, "limit": str(PAGE), "offset": str(at),
        })
        got = [one["title"] for one in answer.get("cargoquery", [])]
        rows.extend(got)
        if len(got) < PAGE:
            break
        at += PAGE
    (OUT / f"{table}.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    print(f"  {table:22} {len(rows):>5} rows")
