"""Compare the seven kind-specific tables against the data page they came from.

Read-only. Each is matched on the key that makes its rows distinct: the item,
or the item and the tier's position where an item has several.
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
    r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\exported\1.21\wiki\ItemExtras-data.json"
)

BLOCKS = {
    "sets": ("ItemSets", ("item",),
             {"item": "Item", "setName": "SetName", "members": "Members"}),
    "cards": ("CardData", ("item",),
              {"item": "Item", "cardId": "CardId", "monster": "Monster",
               "tierRequirement": "TierRequirement", "effect": "Effect",
               "bonus": "Bonus", "category": "Category", "order": "Ordering",
               "dropChance": "DropChance"}),
    "stamps": ("StampData", ("item",),
               {"item": "Item", "itemId": "ItemId", "effectText": "EffectText",
                "effectCode": "EffectCode", "scalingFunc": "ScalingFunc",
                "scalingX1": "ScalingX1", "scalingX2": "ScalingX2",
                "materialItem": "MaterialItem",
                "materialCostBase": "MaterialCostBase",
                "materialCostGrowth": "MaterialCostGrowth",
                "coinCostBase": "CoinCostBase",
                "coinCostGrowth": "CoinCostGrowth",
                "upgradeInterval": "UpgradeInterval",
                "materialTextOffset": "MaterialTextOffset",
                "overlevelSkill": "OverlevelSkill", "upgradeText": "UpgradeText"}),
    "statues": ("StatueData", ("item",),
                {"item": "Item", "statueName": "StatueName", "effect": "Effect",
                 "bonusPerLevel": "BonusPerLevel", "dk": "Dk"}),
    "toolkits": ("FishingToolkits", ("item",),
                 {"item": "Item", "fishingExp": "FishingExp",
                  "fishingPower": "FishingPower", "fishingSpeed": "FishingSpeed",
                  "depth1": "Depth1", "depth2": "Depth2", "depth3": "Depth3",
                  "depth4": "Depth4"}),
    "goldenFoods": ("GoldenFoods", ("item",),
                    {"item": "Item", "effect": "Effect", "amount": "Amount"}),
    "trapBoxTiers": ("TrapBoxTiers", ("item", "ordering"),
                     {"item": "Item", "ordering": "Ordering", "time": "Time",
                      "qtyX": "QtyX", "expX": "ExpX", "shinyX": "ShinyX"}),
}


def same(want: object, got: object) -> bool:
    if want is None:
        return got in (None, "")
    if isinstance(want, int | float):
        try:
            return math.isclose(float(got), float(want), rel_tol=1e-12)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            return False
    return str(want).strip() == html.unescape(str(got or "")).strip()


data = json.loads(SOURCE.read_text(encoding="utf-8"))
trouble = 0
for block, (table, key, column) in BLOCKS.items():
    rows = data[block]
    mine = {tuple(str(one.get(k)) for k in key): one for one in rows}
    live: dict[tuple, dict] = {}
    at = 0
    while True:
        got = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": table,
            "fields": ",".join(column.values()), "limit": "500", "offset": str(at),
        }).get("cargoquery", [])
        if not got:
            break
        for one in got:
            held = one["title"]
            live[tuple(str(held[column[k]]) for k in key)] = held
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
    missing, extra = len(set(mine) - set(live)), len(set(live) - set(mine))
    flag = "" if not (wrong or missing or extra) else "   <-- LOOK"
    print(f"{table:18} live {len(live):5,} | source {len(mine):5,} | "
          f"missing {missing} | extra {extra} | fields wrong {len(wrong)}{flag}")
    for field, count in wrong.most_common():
        print(f"      {field:20} {count:5} | e.g. {example[field]}")
    trouble += len(wrong) + missing + extra
print()
print("all seven match their data page" if not trouble else f"{trouble} problems")
