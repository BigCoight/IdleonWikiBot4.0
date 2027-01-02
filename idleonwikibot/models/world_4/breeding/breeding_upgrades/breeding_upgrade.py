"""PetUpgrade."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import (
    Count,
    DisplayText,
    MaybeNumeric,
    Numeric,
)


class BreedingUpgrade(Model, WordsInDescription):
    """One PetUpgrade row."""

    upgrade_name: DisplayText = column(0)
    filler: DisplayText = column(1)
    material: DisplayText = column(2)
    cost: MaybeNumeric = column(3)
    base_mat_cost: Numeric = column(4)
    cost_mat_scale: Numeric = column(5)
    base_cost: Numeric = column(6)
    cost_scale: Numeric = column(7)
    max_level: Count = column(8)
    description: DisplayText = column(9)
    boost_effect: DisplayText = column(10)
    bonus_qty: Numeric = column(11)

    class Meta:
        width = 12
        match_on = "upgrade_name"
        #: ``PetUpgCostREAL``: Dead DNA, and the meal the upgrade names.
        costs = (
            Cost(formula="{base_mat_cost} * (1 + L) * pow({cost_mat_scale}, L)", currency="Dead DNA", levels="max_level"),
            Cost(formula="{base_cost} * (1 + L) * pow({cost_scale}, L)", levels="max_level", label="Meals per level"),
        )

    def render(self) -> str:
        return str(self.upgrade_name)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The row by its name as the game shows it."""
        return BonusFace(name=self.upgrade_name, text=text)
