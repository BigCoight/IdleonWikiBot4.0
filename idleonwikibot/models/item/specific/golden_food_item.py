"""Golden food."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Numeric, despace
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.desc_item import DescItem


class GoldenFoodData(Model):
    """A golden food's permanent bonus, split from the prose around it."""

    effect: str
    amount: Numeric
    #: The game's key for the bonus (`MiningEff`), the consumable's `Effect`:
    #: `GoldFoodBonuses("MiningEff")` totals the golden foods that carry it.
    key: str = ""

    def render(self) -> str:
        return f"{self.amount:g}x {self.effect}"

    class Meta:
        hide = ("key",)


class GoldenFoodItem(DescItem):
    """Golden food, which is a food with a bonus stated in its first two lines.

    The game writes the bonus as a sentence spread over two description lines,
    then the flavour text after it. Both are published: the bonus on its own,
    because the wiki puts it in a table, and the description with the bonus's
    first clause folded back in so it still reads as a sentence.
    """

    golden_food_data: GoldenFoodData

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        block = definition.require_consumable()
        return cls(
            **BaseItem.from_definition(definition).model_dump(),
            description=cls.describe(definition),
            golden_food_data=GoldenFoodData(
                effect=cls.effect_of(definition), amount=block.amount, key=block.effect
            ),
        )

    @classmethod
    def effect_of(cls, definition: ItemDefinition) -> str:
        block = definition.require_consumable()
        return despace(f"{block.desc_line1} {block.desc_line2}")

    @classmethod
    def describe(cls, definition: ItemDefinition) -> str:
        block = definition.require_consumable()
        # The effect reads "... by 30% ..."; the wiki wants the claim without
        # the number, which is already published as `amount`.
        claim = cls.effect_of(definition).split(" by")[0]
        return f"{claim}. {despace(block.desc_line3)}"
