"""Compare the live ItemUses, ItemRecipes and ItemRecipeSteps against their data.

Read-only. Each table is matched on the key that makes its rows distinct: an
item and its position for uses, the item alone for recipe headers, the recipe
and the step's position for steps.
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
ROOT = pathlib.Path(
    r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\exported\1.21\wiki"
)


def same(want: object, got: object) -> bool:
    if want is None:
        return got in (None, "")
    if isinstance(want, int | float):
        # Cargo returns a Float as a formatted decimal, so compare by value.
        try:
            return math.isclose(float(got), float(want), rel_tol=1e-12)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            return False
    return str(want).strip() == html.unescape(str(got or "")).strip()


def check(table: str, rows: list[dict], column: dict[str, str], key: tuple[str, ...]) -> None:
    mine = {tuple(one.get(k) for k in key): one for one in rows}
    live: dict[tuple, dict] = {}
    at = 0
    fields = ",".join(column.values())
    while True:
        got = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": table,
            "fields": fields, "limit": "500", "offset": str(at),
        }).get("cargoquery", [])
        if not got:
            break
        for one in got:
            held = one["title"]
            found = tuple(
                int(held[column[k]]) if isinstance(mine and rows[0].get(k), int) else held[column[k]]
                for k in key
            )
            live[found] = held
        at += len(got)
    wrong: collections.Counter[str] = collections.Counter()
    example: dict[str, tuple] = {}
    for found, want in mine.items():
        held = live.get(found)
        if held is None:
            continue
        for field, col in column.items():
            if not same(want.get(field), held.get(col)):
                wrong[field] += 1
                example.setdefault(field, (found, want.get(field), held.get(col)))
    print(f"{table}: live {len(live):,} | source {len(mine):,} | "
          f"missing {len(set(mine) - set(live))} | extra {len(set(live) - set(mine))}")
    if wrong:
        for field, count in wrong.most_common():
            print(f"    {field:14} {count:5} differ | e.g. {example[field]}")
    else:
        print("    every field of every row matches")


uses = json.loads((ROOT / "ItemUses-data.json").read_text(encoding="utf-8"))["uses"]
check("ItemUses", uses,
      {"item": "Item", "ordering": "Ordering", "kind": "Kind", "key": "Reference",
       "repository": "Repository", "quantity": "Quantity"},
      ("item", "ordering"))

recipe = json.loads((ROOT / "ItemRecipe-data.json").read_text(encoding="utf-8"))
check("ItemRecipes", recipe["recipes"],
      {"item": "Item", "levelRequired": "LevelRequired", "expGiven": "ExpGiven",
       "craftNumber": "CraftNumber", "tab": "Tab"},
      ("item",))
check("ItemRecipeSteps", recipe["steps"],
      {"recipe": "Recipe", "ordering": "Ordering", "indent": "Indent",
       "item": "Item", "quantity": "Quantity"},
      ("recipe", "ordering"))
