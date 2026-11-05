"""NamedAreaRepo: every named area, one row each."""

from __future__ import annotations

from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_repo import MapRepo


class NamedAreaRepo(Repository[AreaFeature]):
    """One ``area`` row for each map that is an area (`Map.area`), by its name, in the maps' order: an
    area holding nothing else still has its row."""

    place = Place("Maps", plumbing=True)

    maps: MapRepo

    def build(self) -> None:
        for one in self.maps.as_list:
            if one.area:
                row = AreaFeature.on(one, "area", one.area)
                self.add(row.key, row)
