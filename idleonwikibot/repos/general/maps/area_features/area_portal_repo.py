"""AreaPortalRepo: each area's exits into another world and into its side rooms."""

from __future__ import annotations

from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.models.general.maps.map import Map
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_repo import MapRepo


class AreaPortalRepo(Repository[AreaFeature]):
    """Each area's portals, by the map's exits (its transitions, ``exit`` counted from 0):

    - an exit into another world, by that world, once per world, the first exit leading there;
    - an exit into a side room (`Map.side_room_names`), by the room's name, ``side_room`` set; the
      first exit into a map of that name, ``None`` where no exit names one.
    """

    place = Place("Maps", plumbing=True)

    maps: MapRepo

    def build(self) -> None:
        for one in self.maps.as_list:
            if not one.area:
                continue
            leads = [self.maps.get(transition.scene) for transition in one.transitions]
            worlds = [(at, to.world) for at, to in enumerate(leads) if to is not None and to.world != one.world]
            for at, world in worlds:
                if all(world != to for _, to in worlds[:worlds.index((at, world))]):
                    self._add(AreaFeature.on(one, "portal", world, exit=at))
            for room in one.side_room_names:
                self._add(AreaFeature.on(one, "portal", room, exit=_exit_into(leads, room), side_room=True))

    def _add(self, row: AreaFeature) -> None:
        self.add(row.key, row)


def _exit_into(leads: list[Map | None], room: str) -> int | None:
    """The first of ``leads`` into a map shown as ``room``."""
    return next((at for at, to in enumerate(leads) if to is not None and to.shown_name == room), None)
