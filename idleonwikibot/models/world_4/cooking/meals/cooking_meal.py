"""Meal."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.term_row import TermKey
from idleonwikibot.models._core.types import DisplayText, Numeric


class CookingMeal(BonusCurved):
    """One Meal row."""

    name: DisplayText = column(0)
    cooking_req: Numeric = column(1)
    bonus_qty: Numeric = column(2)
    bonus_text: DisplayText = column(3)
    description: DisplayText = column(4)
    bonus_key: DisplayText | None = column(5, late=True, default=None)

    class Meta:
        match_on = "name"
        hide = ("bonus_key",)

    def render(self) -> str:
        return str(self.name)

    #: ``level × MealINFO[r][2]`` (``TalentCalc(-6)``).
    level_times: ClassVar[str] = "bonus_qty"

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The key a stat formula's term finds the row by: its ``bonus_key``."""
        return [] if self.bonus_key is None else [(str(self.bonus_key), None)]

    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the row: its ``bonus_text``."""
        return str(self.bonus_text)
