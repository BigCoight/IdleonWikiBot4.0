"""AreaVendorRepo: the areas that have a vendor."""

from __future__ import annotations

from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.items.vendors.vendor_repo import VendorRepo


class AreaVendorRepo(Repository[AreaFeature]):
    """One ``vendor`` row for each area whose map a vendor stands on (`VendorRepo`), in the maps' order."""

    place = Place("Maps", plumbing=True)

    maps: MapRepo
    vendors: VendorRepo

    def build(self) -> None:
        stocked = {one.map_index for one in self.vendors.as_list}
        for one in self.maps.as_list:
            if one.area and one.id in stocked:
                row = AreaFeature.on(one, "vendor")
                self.add(row.key, row)
