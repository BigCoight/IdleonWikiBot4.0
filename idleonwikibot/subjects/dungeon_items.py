"""``Module:DungeonItems/data.json``: the dungeons' RNG items.

- **Items** (`DungeonItemRepo`): each item in the game's order, with its rarity,
  its description and next-level text, its starting value, what a level adds,
  its highest level, and the cost of a level as a formula on ``L`` in the
  calculator gadget's language (``costFormula``): the game's ``RngUpgCost``,
  ``floor((1 + 0.7 × L^(1.5 + 0.05L)) × (1 + (r + 1) × 4^((r + 2.348) ÷ 2.348)))``
  for an item of rarity ``r`` (its place in `DungeonItemRepo`'s rarities).

Each item is an {{RNGItem}} box, declared as a template a row. The keys the
unconverted ``Module:DungeonItems`` reads are published beside it until
nothing reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.rule_formula import CostRead
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world7.table_rules import DUNGEON_ITEM_COST
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.dungeons.dungeon_item_repo import (
    RARITIES,
    RARITY,
    DungeonItemRepo,
)

#: ``RngUpgCost``, read with an item's level as ``L``.
COST = CostRead(DUNGEON_ITEM_COST, "RngUpgCost", "DungUpg[0][t]")


def cost_formula(source: Source, key: str, rarity: int) -> str:
    """The cost of item ``key``'s next level at level ``L``: the game's ``RngUpgCost``,
    which grows with the item's rarity (``DungItems[key][3]``). ``key`` is the
    item's place in ``DungItems``, as text."""
    return COST.price(source, [key], {"CustomMaps": {"h": {"DungItems": {"h": {key: {RARITY: rarity}}}}}}).formula


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _items(source: Source) -> list[dict[str, Any]]:
    return [
        {
            "name": said(one.name),
            "rarity": str(one.rarity),
            "text": said(one.description),
            "levelText": said(one.level_text),
            "base": one.base_value,
            "perLevel": one.increment,
            "maxLevel": one.max_level,
            "costFormula": cost_formula(source, str(position), RARITIES.index(str(one.rarity))),
            "achievement": said(one.unlock_achievement) if one.unlock_achievement else None,
            "world": one.unlock_world,
        }
        for position, one in enumerate(source.repo(DungeonItemRepo).as_list)
    ]


class DungeonItems(Subject):
    """The dungeons' RNG items, each an {{RNGItem}} box."""

    # One rarity's items (rarity=). An item's { is its value: its level-1 value
    # and what each level adds, counted from level 1, computed by its own level
    # box with its cost lines (the bot's formula), and the achievement that
    # unlocks it with its world (none for an item the dungeons start with).
    items = Table("item_rows", key="name", filters=("rarity",))

    def item_rows(self) -> list[dict[str, Any]]:
        return [
            {"name": one["name"], "rarity": one["rarity"], "text": one["text"], "max_level": one["maxLevel"],
             "curve": {"kind": "add", "per": one["perLevel"], "base": one["base"], "offset": -1},
             "cost_formula": one["costFormula"], "per_level": one["perLevel"],
             "increment": re.sub(r"^\s*Next Lv:\s*", "", one["levelText"]),
             "achievement": one["achievement"], "world": one["world"]}
            for one in _items(self.source)
        ]
