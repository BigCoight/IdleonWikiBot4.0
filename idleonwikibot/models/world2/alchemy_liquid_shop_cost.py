"""One purchase from the Alchemy Liquid Shop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class AlchemyLiquidShopCost(Model):
    """What the ``purchase``-th buy of a Liquid Shop item costs, in each liquid it takes.

    ``costs`` runs over the liquids the item names, in the order the row names
    them (``AlchemyDescription[5][item]`` columns 5 onwards), and
    ``liquids`` holds those names.
    """

    #: The item's row in the Liquid Shop.
    item: Count
    name: DisplayText
    #: Purchases already made of it, ``CauldronInfo[10][item]``, from 0.
    purchase: Count
    liquids: list[str] = []
    #: ``CauldronStats("CauldronCosts")`` per liquid.
    costs: list[Numeric] = []

    def render(self) -> str:
        return f"{self.name} #{self.purchase}: " + ", ".join(f"{one:g}" for one in self.costs)
