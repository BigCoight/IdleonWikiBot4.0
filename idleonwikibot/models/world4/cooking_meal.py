"""Meal."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, Numeric


class CookingMeal(Model):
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

    def render(self) -> str:
        return str(self.name)
