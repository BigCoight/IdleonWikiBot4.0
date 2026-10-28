"""The shops' price rule, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.items.vendors.vendor_buy_price import VENDOR_BUY_PRICE
from idleonwikibot.models.items.vendors.vendor_price import VendorPrice
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row.
ONLY = "price"


class VendorPriceFacts(Repository[VendorPrice]):
    """One row, ``price``, from the ``vendor_buy_price`` code fact.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("Vendors")

    def build(self) -> None:
        fact = self.fact(VENDOR_BUY_PRICE)
        if fact is None:
            return
        self.add(ONLY, VendorPrice(multiplier=fact.multiplier, bribe=fact.bribe))
