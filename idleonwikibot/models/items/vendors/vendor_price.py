"""What a shop asks for an item: a multiple of its sell price."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class VendorPrice(Model):
    """The shops' price rule (``vendor_buy_price``): ``multiplier`` times an
    item's sell price, before the bribe numbered ``bribe`` takes its share off."""

    multiplier: float
    bribe: str

    def render(self) -> str:
        return f"{self.multiplier:g} x sell price"
