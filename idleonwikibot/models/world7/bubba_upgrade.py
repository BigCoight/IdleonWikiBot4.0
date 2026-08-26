"""BubbaUpgrade."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class BubbaUpgrade(Model):
    """One row of the game's BubbaUpg data."""

    name: DisplayText = column(0)
    x0: Numeric = column(1)
    cost_exponent: Numeric = column(2)
    bonus: Count = column(3)
    max_level: Count = column(4)
    x2: Count = column(5)
    x3: Count = column(6)
    description: DisplayText = column(7)

    class Meta:
        width = 8
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
