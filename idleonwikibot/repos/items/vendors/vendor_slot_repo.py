"""Each shop's stock, slot by slot, priced by the game's ``BuyPrice`` rule."""

from __future__ import annotations

from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.items.vendors.vendor_slot import VendorSlot
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.vendors.vendor_price_facts import VendorPriceFacts
from idleonwikibot.repos.items.vendors.vendor_repo import VendorRepo


class VendorSlotRepo(Repository[VendorSlot]):
    """Every item each shop stocks, keyed ``<shop> <n>``: the shops in the game's order, each named by
    its map, and a slot's price the sell price times ``BuyPrice``'s multiplier (`VendorPriceFacts`)."""

    place = Place("Vendors")

    shops: VendorRepo
    maps: MapNameRepo
    catalogue: ItemRepo
    prices: VendorPriceFacts

    def build(self) -> None:
        maps = self.maps.as_list
        rule = next(iter(self.prices.as_list), None)
        for shop in self.shops.as_list:
            name = maps[shop.map_index].name
            for number, stocked in enumerate(shop.stock, start=1):
                found = self.catalogue.get(stocked.item)
                sell = found.specific.sell_price if found is not None and found.specific is not None else None
                self.add(f"{name} {number}", VendorSlot(
                    slot=f"{name} {number}", shop=name, number=number, item=ItemId(stocked.item),
                    price=None if rule is None or sell is None else rule.multiplier * sell, stock=stocked.quantity,
                ))
