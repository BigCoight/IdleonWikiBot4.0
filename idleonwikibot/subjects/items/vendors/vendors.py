"""``Module:Vendors/data.json``: what each shop sells, for how much, and how many a day.

- **Shops** (`VendorRepo`, `MapNameRepo`): the nine shops in the game's order,
  each named by the map it stands on.
- **Prices** (`VendorPriceFacts`, `ItemRepo`): ``BuyPrice`` in the game's code,
  ``4 × sell price``, before the price bribe takes its share off.
- **Stock**: ``ShopQTY``, the daily stock before ``ShopQtyBonus``.

``Module:Vendors`` lays it out: a picker of the shops' vendors, and a section
per shop.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.vendors.vendor_price_facts import ONLY, VendorPriceFacts
from idleonwikibot.repos.items.vendors.vendor_repo import VendorRepo

#: The wiki's pictures of each shop's vendor, where the file is not
#: ``<shop> Vendor.gif``.
VENDOR_FILES = {"Blunder Hills": "Blunder Hills Vend.gif", "YumYum Grotto": "Yum Yum Grotto Vendor.gif"}


def vendor_file(shop: str) -> str:
    """The wiki's picture of a shop's vendor."""
    return VENDOR_FILES.get(shop, f"{shop} Vendor.gif")


class Vendors(Subject):
    """Each shop's stock: a section per shop, a row per item in the shop's order."""

    place = Place("Vendors")

    # Data only: Module:Vendors lays it out (a section per shop, with a picker).
    shop = Table("shop_rows", key="slot", notes=False, pictures=("vendor_file",))

    def shop_rows(self) -> list[dict[str, Any]]:
        maps = self.source.repo(MapNameRepo).as_list
        items = self.source.repo(ItemRepo)
        rule = self.source.repo(VendorPriceFacts).by_key.get(ONLY)
        rows = []
        for shop in self.source.repo(VendorRepo).as_list:
            name = str(maps[int(shop.map_index)].name)
            for number, stocked in enumerate(shop.stock, start=1):
                item = items.get(stocked.item)
                sell = getattr(item.specific, "sell_price", None) if item and item.specific else None
                rows.append({
                    "slot": f"{name} {number}",
                    "shop": name,
                    "vendor_file": vendor_file(name),
                    "number": number,
                    "item": self.source.item_name(stocked.item),
                    "price": None if rule is None or sell is None else rule.multiplier * float(sell),
                    "stock": int(stocked.quantity),
                })
        return rows
