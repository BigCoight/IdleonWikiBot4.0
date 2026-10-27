"""GamingSuperbits."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class GamingSuperbit(Model):
    """One GamingSuperbits row."""

    description: DisplayText = column(0)
    #: `SuperbitCost = this * 10 ** cost_exponent`.
    cost_mantissa: Count = column(1)
    #: The power of ten in the cost.
    cost_exponent: Count = column(2)
    name: DisplayText = column(3)

    class Meta:
        width = 4
        match_on = "description"

    def render(self) -> str:
        return str(self.description)
