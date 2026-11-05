"""AreaCritterRepo: every trapping critter of each area."""

from __future__ import annotations

from idleonwikibot.models._core.types import shipped
from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.world_3.trapping.trapping_critter_repo import TrappingCritterRepo


class AreaCritterRepo(Repository[AreaFeature]):
    """Each trapping critter in the area of its map (`TrappingCritterRepo`), by its name (its item's
    where the game ships none), its item as ``id``, in the critters' order."""

    place = Place("Maps", plumbing=True)

    maps: MapRepo
    critters: TrappingCritterRepo

    def build(self) -> None:
        maps = self.maps.as_list
        for critter in self.critters.as_list:
            place = maps[critter.map_index] if 0 <= critter.map_index < len(maps) else None
            if place is not None and place.area:
                name = critter.internal_name if critter.display_name is None else shipped(critter.display_name)
                row = AreaFeature.on(place, "critter", name, id=critter.internal_name)
                self.add(row.key, row)
