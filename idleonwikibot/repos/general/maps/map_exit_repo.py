"""Every way out of every map, and the kills its portal asks for, from the scenes' code."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.general.maps.scene_portals import SCENE_PORTALS
from idleonwikibot.models.general.maps.map_exit import MapExit
from idleonwikibot.overrides.constants import bot_parameter, pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo

#: How far a portal may stand from the exit it serves: the scene makes it a few
#: pixels off the place `_PortalsXY` lists.
NEAR = bot_parameter(12, why="a bound, step or probe of the bot's own search, not a value of the game")

#: The portal ID of a portal with no requirement.
NO_REQUIREMENT = pending(-1)


def _portal(exit_at: int, place: list[Any], portals: list[list[Any]], exits: int) -> list[Any] | None:
    """The portal serving an exit: the one standing at it, else the one in its place in the scene's order."""
    if len(place) >= 2 and place[0] is not None and place[1] is not None:
        near = [one for one in portals
                if one[0] is not None and one[1] is not None
                and abs(one[0] - place[0]) <= NEAR and abs(one[1] - place[1]) <= NEAR]
        if len(near) == 1:
            return near[0]
    if len(portals) == exits:
        return portals[exit_at]
    return None


class MapExitRepo(Repository[MapExit]):
    """One row per exit of every map whose scene lists its exits, keyed ``map:exit``.

    **A map's one requirement no portal carries goes to its one exit with no
    portal**: the scene lists the exit and the map lists the requirement, and
    the portal between them is made somewhere the scene's code does not show
    (Jungle Perimeter's way into The Base of the Bark). Where more than one of
    either is left, the requirements are reported, not guessed onto an exit.
    """
    place = Place("Maps", plumbing=True)

    maps: MapRepo
    layouts: MapLayoutRepo

    def build(self) -> None:
        fact = self.fact(SCENE_PORTALS)
        if fact is None:
            return
        scene_of = {str(one.name): str(int(one.id)) for one in self.layouts.as_list}
        map_of = {str(one.internal_name): int(one.id) for one in self.maps.as_list}
        for one in self.maps.as_list:
            scene = fact.scenes.get(scene_of.get(str(one.internal_name), ""))
            if scene is None:
                continue
            exits, portals = scene.exits, scene.portals
            requirements = list(one.portal_requirements)
            placed: set[int] = set()
            rows: list[dict[str, Any]] = []
            for at, transition in enumerate(one.transitions):
                place = exits[at] if at < len(exits) else []
                portal = _portal(at, place, portals, len(exits))
                portal_id = None if portal is None or portal[2] is None else int(portal[2])
                need = None
                if portal_id is not None and portal_id != NO_REQUIREMENT:
                    if portal_id < len(requirements):
                        need = requirements[portal_id]
                        placed.add(portal_id)
                    else:
                        self.version.problem(f"{one.name}: exit {at}'s portal {portal_id} has no requirement listed")
                rows.append({
                    "map": int(one.id), "exit": at, "to_map": map_of.get(str(transition.scene)),
                    "to_scene": str(transition.scene), "x": place[0] if place else None,
                    "y": place[1] if len(place) > 1 else None,
                    "portal_id": None if portal_id == NO_REQUIREMENT else portal_id, "requirement": need,
                    "portalless": portal is None,
                })
            left = [at for at, need in enumerate(requirements) if need and at not in placed]
            bare = [row for row in rows if row["portalless"]]
            if len(left) == 1 and len(bare) == 1:
                bare[0]["portal_id"], bare[0]["requirement"] = left[0], requirements[left[0]]
                placed.add(left[0])
            for row in rows:
                row.pop("portalless")
                self.add(f"{row['map']}:{row['exit']}", MapExit(**row))
            for portal_id, need in enumerate(requirements):
                if need and portal_id not in placed:
                    self.version.problem(f"{one.name}: requirement {portal_id} ({need:g} kills) is on no exit's portal")
