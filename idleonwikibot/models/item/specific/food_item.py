"""Food and alchemy oils."""

from __future__ import annotations

from idleonwikibot.models.item.definition import ItemDefinition
from idleonwikibot.models.item.specific.desc_item import DescItem


class FoodItem(DescItem):
    """Anything eaten or drunk: health food, boost food, alchemy oils.

    Like an ore, its description carries two blanks -- ``[`` for how much and
    ``]`` for the cooldown -- but here the cooldown is written without a unit,
    because the game's own sentence already supplies one.

    3.0 called this ``ACItem``, which says nothing about what it holds.
    """

    @classmethod
    def describe(cls, definition: ItemDefinition) -> str:
        block = definition.require_consumable()
        return (
            block.description.replace("[", f"{block.amount:g}")
            .replace("]", f"{block.cooldown:g}")
        )
