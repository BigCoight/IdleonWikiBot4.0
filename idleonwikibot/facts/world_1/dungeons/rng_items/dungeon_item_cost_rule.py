"""A dungeon RNG item's upgrade cost by its level and rarity."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

DUNGEON_ITEM_COST = rules_fact(
    "dungeon_item_cost_rule", "DungeonCalc", ("RngUpgCost",),
    "a dungeon RNG item's upgrade cost by its level and rarity",
    place=Place("Dungeons", "RNG Items"),
)
