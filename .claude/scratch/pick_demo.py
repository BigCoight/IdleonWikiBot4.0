"""Two items of each kind, chosen for having something to show. Read-only."""

from __future__ import annotations

import collections
import html
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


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


items = {one["InternalName"]: one for one in
         pull("ItemData", "InternalName,Name,Type,SlabOrder")}
sources = collections.Counter(one["Item"] for one in pull("ItemSourceData", "Item"))
uses = collections.Counter(one["Item"] for one in pull("ItemUses", "Item"))
recipes = {one["Recipe"] for one in pull("ItemRecipeSteps", "Recipe")}
extras = {name: {one["Item"] for one in pull(name, "Item")}
          for name in ("CardData", "StampData", "StatueData", "FishingToolkits",
                       "GoldenFoods", "TrapBoxTiers")}
#: A card's `Monster` is the internal name of what it depicts, so this is the
#: set of items that have a card -- not the set of cards.
depicted = {one["Monster"] for one in pull("CardData", "Item,Monster")}
sets = {one["Item"] for one in pull("ItemSets", "Item")}


def score(internal: str) -> int:
    return sources[internal] * 2 + uses[internal] + (5 if internal in recipes else 0)


def best(where, count=2):
    got = [k for k in items if where(k)]
    got.sort(key=score, reverse=True)
    return got[:count]


GROUPS = {
    "Resource with a card": lambda k: k in depicted and items[k]["Type"] in ("Ore", "Log", "Fish", "Bug"),
    "Equipment in a set": lambda k: k in sets and k in recipes,
    "Weapon": lambda k: items[k]["Type"] in ("Spear", "Bow", "Wand", "Sword", "Axe") and k in recipes,
    "Statue": lambda k: k in extras["StatueData"],
    "Stamp": lambda k: k in extras["StampData"],
    "Golden food": lambda k: k in extras["GoldenFoods"],
    "Trap box": lambda k: k in extras["TrapBoxTiers"],
    "Fishing toolkit": lambda k: k in extras["FishingToolkits"],
    "Card": lambda k: items[k]["Type"] == "Card",
    "Obol": lambda k: items[k]["Type"] and "Obol" in items[k]["Type"],
    "Bag or storage": lambda k: items[k]["Type"] in ("Carry Bag", "Storage"),
    "Trophy": lambda k: items[k]["Type"] == "Trophy",
}

print(f"{'group':24} {'internal':26} {'name':34} src use rec")
picked: dict[str, list[str]] = {}
for group, where in GROUPS.items():
    got = best(where)
    picked[group] = got
    for k in got:
        print(f"{group:24} {k:26} {html.unescape(items[k]['Name'])[:33]:34} "
              f"{sources[k]:3} {uses[k]:3} {'y' if k in recipes else '-'}")
    if not got:
        print(f"{group:24} (nothing matched)")

import json, pathlib
pathlib.Path(".claude/scratch/demo_picks.json").write_text(
    json.dumps({g: [{"internal": k, "name": html.unescape(items[k]["Name"]),
                     "type": items[k]["Type"]} for k in v]
                for g, v in picked.items()}, ensure_ascii=False, indent=1),
    encoding="utf-8")
