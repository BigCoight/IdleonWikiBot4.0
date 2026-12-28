"""One of Glimbo's trades at Minehead: the item it takes, and how its price grows."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import Count, Numeric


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
    #: The vault upgrade whose max level each trade made raises
    #: (`Research[26]`).
    vault_upgrade: Count
    #: Whether that raise is multiplied by one plus Research grid bonus 169 and
    #: event-shop bonus 40 (`Research[29]` is 1).
    vault_raise_boosted: bool

    class Meta:
        match_on = "index"
        hide = ("index",)
        costs = (Cost(
            formula="floor((1 + 2.5 * L) * pow({cost_growth}, L))", paid_in="item", label="Price by trades made",
        ),)

    def render(self) -> str:
        return str(self.item)
