"""AreaNpcRepo: every NPC the game places in each area."""

from __future__ import annotations

from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo


class AreaNpcRepo(Repository[AreaFeature]):
    """Each area's NPCs (`NpcRepo`'s placements), each by its name with its internal name (its picture)
    as ``id``: in the order the map's layout places their pictures (`MapLayout.picture_places`), the rest after by name."""

    place = Place("Maps", plumbing=True)

    maps: MapRepo
    npcs: NpcRepo
    layouts: MapLayoutRepo

    def build(self) -> None:
        for one in self.maps.as_list:
            layout = self.layouts.get(one.internal_name)
            places = layout.picture_places() if layout is not None else {}
            placed = [npc for npc in self.npcs.as_list
                      if one.area and any(place.internal_name == one.internal_name for place in npc.derived_maps)]
            placed.sort(key=lambda npc: (places.get(npc.internal_name, len(places)), npc.name))
            for npc in placed:
                row = AreaFeature.on(one, "npc", npc.name, id=npc.internal_name)
                self.add(row.key, row)
