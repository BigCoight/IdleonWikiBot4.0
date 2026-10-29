"""The shops."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Figures, Texts, values_of, whole_of
from idleonwikibot.models.items.vendors.vendor import Vendor, VendorStock
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section, Value
from idleonwikibot.repos._core.places import Place


class VendorRepo(Repository[Vendor]):
    """`ShopNames`, `ShopQTY` and `ShopLocations`, keyed by the map index.

    Three sections read in step, each nine entries long: the *n*th shop's items,
    its quantities and its map. **The map index is carried, not resolved to a
    name**: resolving it here would make this repository wait on `MapNameRepo`
    to produce a label its own reader can look up.
    """

    shop_names = Section(Texts, "ShopNames")
    shop_quantities = Section(Texts, "ShopQTY")
    shop_locations = Value(Figures, "ShopLocations")
    columns_from = "ShopNames"
    place = Place("Vendors")

    def build(self) -> None:
        items = values_of(self.shop_names)
        counts = values_of(self.shop_quantities)
        maps = self.shop_locations.values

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
                    map_index=whole_of(maps[index]),
                    stock=[
                        VendorStock(item=str(item), quantity=whole_of(counts[index][at]))
                        for at, item in enumerate(stocked)
                        if at < len(counts[index])
                    ],
                ),
            )
