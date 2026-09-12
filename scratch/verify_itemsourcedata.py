"""Compare every row of the live ItemSourceData table against its data page.

Read-only. Rows are matched on (Item, Ordering), which is what makes the pair a
key: an item's sources are a list and two of them can otherwise look identical.
"""

from __future__ import annotations

import collections
import html
import json
import math
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
SOURCE = pathlib.Path(
    r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\exported\1.21\wiki\ItemSource-data.json"
)
COLUMN = {
    "item": "Item", "ordering": "Ordering", "kind": "Kind",
    "reference": "Reference", "name": "SourceName", "page": "Page",
    "quantity": "Quantity", "chance": "Chance", "namedBy": "NamedBy",
    "origin": "Origin", "runtime": "Runtime",
}

rows = json.loads(SOURCE.read_text(encoding="utf-8"))["sources"]
mine = {(one["item"], one["ordering"]): one for one in rows}

live: dict[tuple[str, int], dict[str, str]] = {}
at = 0
fields = ",".join(COLUMN.values())
while True:
    got = WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "ItemSourceData",
        "fields": fields, "limit": "500", "offset": str(at),
        "order by": "Item,Ordering",
    }).get("cargoquery", [])
    if not got:
        break
    for one in got:
        held = one["title"]
        live[(held["Item"], int(held["Ordering"]))] = held
    at += len(got)

print(f"live rows {len(live):,} | source rows {len(mine):,}")
print(f"  in the source, absent from the table : {len(set(mine) - set(live))}")
print(f"  in the table, absent from the source : {len(set(live) - set(mine))}")


def same(want: object, got: object) -> bool:
    if want is None:
        return got in (None, "")
    if isinstance(want, int | float):
        # Cargo hands a Float back as a formatted decimal -- `0.0000012` for a
        # double whose shortest exact spelling is `1.2000000000000002e-06` --
        # so the two agree to within a unit in the last place and disagree as
        # strings. Measured across 4,139 chances: the worst relative error is
        # 3.1e-16, against a double epsilon of 2.2e-16. A tolerance is the
        # right test; exact equality would report 833 differences that are not.
        try:
            return math.isclose(float(got), float(want), rel_tol=1e-12)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            return False
    return str(want).strip() == html.unescape(str(got or "")).strip()


wrong: collections.Counter[str] = collections.Counter()
examples: dict[str, tuple[object, object, object]] = {}
for key, want in mine.items():
    got = live.get(key)
    if got is None:
        continue
    for field, column in COLUMN.items():
        if not same(want.get(field), got.get(column)):
            wrong[field] += 1
            examples.setdefault(field, (key, want.get(field), got.get(column)))

print(f"\nfields disagreeing: {len(wrong)}")
for field, count in wrong.most_common():
    key, want, got = examples[field]
    print(f"  {field:12} {count:5} rows | e.g. {key}: meant {want!r}, stored {got!r}")
if not wrong:
    print("  none -- every field of every row matches the data page")
