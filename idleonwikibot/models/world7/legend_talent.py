"""LegendTalent."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric


class LegendTalent(Model):
    """One row of the game's LegendTalents data."""

    name: DisplayText = column(0)
    max_level: Count = column(1)
    bonus_value: MaybeNumeric = column(2)
    x3: DisplayText = column(3)
    bonus: DisplayText = column(4)
    description: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
