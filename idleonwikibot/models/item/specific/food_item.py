"""Food and alchemy oils."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.desc_item import DescItem


class FoodItem(DescItem):
    """Anything eaten or drunk: health food, boost food, alchemy oils.

    Like an ore, its description carries two blanks -- ``[`` for how much and
    ``]`` for the cooldown -- but here the cooldown is written without a unit,
    because the game's own sentence already supplies one.
    """

    #: The game's key for the food's effect, the consumable's `Effect`
    #: (`MiningSpeedBoosts`): `TotalFoodBonuses("MiningSpeedBoosts")` totals the
    #: equipped foods that carry it.
    key: str = ""

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        block = definition.require_consumable()
        return cls(
            **BaseItem.from_definition(definition).model_dump(),
            description=cls.describe(definition),
            key=block.effect,
        )

    @classmethod
    def describe(cls, definition: ItemDefinition) -> str:
        block = definition.require_consumable()
        return (
            block.description.replace("[", f"{block.amount:g}")
            .replace("]", f"{block.cooldown:g}")
        )

    class Meta(BaseItem.Meta):
        hide = ("key",)
