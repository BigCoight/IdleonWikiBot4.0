"""One of Glimbo's trades at Minehead: the item it takes, and how its price grows."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, Numeric


class MineheadGlimboTrade(Model):
    """One of Glimbo's trades at Minehead: the item it takes, and how its price grows.

    Read from entries 27, 28 of the ragged ``Research`` list, in step.
    """

    #: The position within each entry, from 0.
    index: Count
    #: The item paid, by internal id.
    item: str
    #: The cost's base, raised to the trades made.
    cost_growth: Numeric

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.item)
