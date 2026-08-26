"""ZenithMarket."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ZenithMarket(Model):
    """One row of the game's ZenithMarket data."""

    name: DisplayText = column(0)
    unlock_cost: Numeric = column(1)
    cost_exponent: Numeric = column(2)
    max_level: Count = column(3)
    bonus_per_level: Numeric = column(4)
    x1: Count = column(5)
    description: DisplayText = column(6)

    class Meta:
        width = 7
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
