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

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.dungeons.dungeon_item_repo import RARITIES, DungeonItemRepo

#: ``RngUpgCost``'s rarity step: the price grows by 4 to the power of the rarity
#: over this.
RARITY_STEP = 2.348


def cost_formula(rarity: int) -> str:
    """The cost of an item's next level at level ``L``: ``RngUpgCost`` for rarity ``rarity``."""
    factor = 1 + (rarity + 1) * 4 ** ((rarity + RARITY_STEP) / RARITY_STEP)
    return check(f"floor((1 + 0.7 * pow(L, 1.5 + 0.05 * L)) * {number(factor)})")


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
            "costFormula": cost_formula(RARITIES.index(str(one.rarity))),
        }
        for one in source.repo(DungeonItemRepo).as_list
    ]


class DungeonItems(Subject):
    """The dungeons' RNG items, each an {{RNGItem}} box."""

    # One rarity's items (rarity=). An item's { is its value: its level-1 value
    # and what each level adds, counted from level 1, computed by its own level
    # box with its cost lines (the bot's formula). The achievement and world
    # that unlock it are a note's achievement= and world=.
    items = Table(
        "item_rows", key="name", filters=("rarity",), template="RNGItem",
        columns=[
            col.plain(None, "name"),
            col.level_group(None, "name", id="desc", max=Field("max_level"), least=1, body=[
                col.text(field="text", fill={"{": col.per_level(field="curve")}),
                col.costs(formula="cost_formula", max="max_level", least=1),
            ]),
            col.text(None, "increment", fill={"{": col.number(field="per_level", format="%.10g")}),
            col.plain(None, "rarity"),
            col.number(None, "max_level", id="maxlvl", format="%.0f"),
            col.note(None, id="achievement"),
            col.note(None, id="world"),
        ],
    )

    def item_rows(self) -> list[dict[str, Any]]:
        return [
            {"name": one["name"], "rarity": one["rarity"], "text": one["text"], "max_level": one["maxLevel"],
             "curve": {"kind": "add", "per": one["perLevel"], "base": one["base"], "offset": -1},
             "cost_formula": one["costFormula"], "per_level": one["perLevel"],
             "increment": re.sub(r"^\s*Next Lv:\s*", "", one["levelText"])}
            for one in _items(self.source)
        ]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:DungeonItems`` reads until its boxes are drawn from ``_tables``."""
        return {"items": _items(self.source)}
