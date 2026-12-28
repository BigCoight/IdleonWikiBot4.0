"""An Ore Muncher food: what feeding it costs and what each level gives."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.types import Count, DisplayText, ItemId, Numeric


class OreMunchFood(BonusCurved):
    """One row of an `OreMunch` group: a food of Ore Muncher `muncher`, bought by levels.

    `UpgBonus(muncher, food)` is column 3 times the food's level; `CostQTY` is column 1 times
    column 2 to the level, times the muncher's cost reduction.
    """

    muncher: Count
    food: Count
    name: DisplayText = column(0)
    base_cost: Numeric = column(1)
    cost_growth: Numeric = column(2)
    bonus_per_level: Numeric = column(3)
    #: `{` is the bonus, `}` the multiplier 1 + bonus/100, `$` the bonus alone.
    effect: DisplayText = column(4)

    class Meta:
        title = "name"
        #: The muncher's and the food's places on the screen, from 0: the key, never a value.
        hide: tuple[str, ...] = ("muncher", "food")

    def render(self) -> str:
        return f"{self.muncher}:{self.food} {self.name}"

    level_times: ClassVar[str] = "bonus_per_level"


class OreMunchFoodItem(Model):
    """The item a food's levels are paid in: the screen's item name before the food's cost type, and the cost type."""

    item: ItemId

    def render(self) -> str:
        return str(self.item)
