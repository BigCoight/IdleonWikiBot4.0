"""One shop and what it stocks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ShippedName


class VendorStock(Model):
    """One item a shop sells, and how many it keeps."""

    item: str
    quantity: Count
    display_name: ShippedName = None

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.quantity}x {self.display_name or self.item}"


class Vendor(Model):
    """A shop, identified by the map it stands on.

    Three sections in step: what each shop stocks, how many of each, and the map
    index it is on. The name is the map's, resolved by whoever holds
    `MapNameRepo`. Resolving it here makes a shop repository depend on a map
    repository to print a label.
    """

    map_index: Count
    stock: list[VendorStock] = []

    class Meta:
        match_on = "map_index"
        hide = ("map_index",)

    def render(self) -> str:
        return f"Shop on map {self.map_index}: {len(self.stock)} items"
