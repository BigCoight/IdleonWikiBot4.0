"""What each level of an Orblet Shop upgrade costs."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class OrbletMarketPrice(Model):
    """One upgrade's price for every level it can be bought at.

    Run from the game's rule, ``Thingies("OrbletMarketCost", t)``, with the
    upgrade's level bound: :attr:`prices` holds the price of going from level
    ``n`` to ``n + 1`` at position ``n``, from none to the upgrade's most.
    """

    #: The upgrade's name, as `OrbletMarketUpgradeRepo` keys it.
    name: str
    #: Its row of ``OrbletMarket``, from 0.
    position: int
    prices: list[Numeric]

    class Meta:
        match_on = "name"
        #: The prices are the upgrade's declared cost worked out at each level.
        hide = ("position", "prices")

    def render(self) -> str:
        return f"{self.name}: {self.prices[0] if self.prices else '-'} first"
