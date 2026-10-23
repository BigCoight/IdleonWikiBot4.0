"""Meal."""

from __future__ import annotations

from idleonwikibot.models.base import column
from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import DisplayText, Numeric


class CookingMeal(BonusCurved):
    """One Meal row."""

    name: DisplayText = column(0)
    cooking_req: Numeric = column(1)
    bonus_qty: Numeric = column(2)
    bonus_text: DisplayText = column(3)
    description: DisplayText = column(4)
    bonus_key: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "name"
        hide = ("bonus_key",)

    def render(self) -> str:
        return str(self.name)

    def own_curve(self) -> LevelCurve | None:
        """``level × MealINFO[r][2]`` (``TalentCalc(-6)``)."""
        return LevelCurve.per_level(self.bonus_qty)
