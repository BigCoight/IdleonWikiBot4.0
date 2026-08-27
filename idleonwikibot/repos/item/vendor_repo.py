"""The shops."""

from __future__ import annotations

from idleonwikibot.models.item.vendor import Vendor, VendorStock
from idleonwikibot.repos.base import Repository


class VendorRepo(Repository[Vendor]):
    """`ShopNames`, `ShopQTY` and `ShopLocations`, keyed by the map index.

    Three sections read in step, each nine entries long: the *n*th shop's items,
    its quantities and its map. 3.0 reached all three with a regular expression
    over section text and resolved the map index to a name here, which made this
    depend on `MapNameRepo` to produce a label; the index is carried instead.
    """

    sections = ("ShopNames", "ShopQTY", "ShopLocations")
    columns_from = "ShopNames"
    category = "Item"

    def build(self) -> None:
        items = self.section("ShopNames")
        counts = self.section("ShopQTY")
        maps = self.section("ShopLocations")

        if not len(items) == len(counts) == len(maps):
            self.version.problem(
                f"The shop sections are not in step: ShopNames has {len(items)} "
                f"shop(s), ShopQTY {len(counts)} and ShopLocations {len(maps)}"
            )

        for index, stocked in enumerate(items):
            if index >= len(counts) or index >= len(maps):
                continue
            if len(counts[index]) != len(stocked):
                self.version.problem(
                    f"Shop {index} stocks {len(stocked)} item(s) but ShopQTY "
                    f"gives {len(counts[index])} quantity(ies)"
                )
            self.add(
                str(maps[index]),
                Vendor(
                    map_index=maps[index],
                    stock=[
                        VendorStock(item=str(item), quantity=counts[index][at])
                        for at, item in enumerate(stocked)
                        if at < len(counts[index])
                    ],
                ),
            )
