"""The map metadata nothing had read."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.enemies.map_scene import MapScene, MapTransition
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import placeholder_names
from idleonwikibot.repos._core.places import Place

#: The game's blanks. `_` marks an empty slot and `Na` a map with no nodes.
BLANK, NO_NODES = "_", "Na"

#: A transition is a map index and the scene name it leads to.
TRANSITION_WIDTH = section_column(2)


class MapSceneRepo(Repository[MapScene]):
    """Four map tables, joined by position and keyed by the map index.

    `MapMainNPC`, `MapAFKtargetSide`, `SceneTransitions` and `SceneNPCnodes` are
    each 327 long, the same as the map table, and none was read by anything.

    A map with nothing to say -- no NPC, no side target, nowhere to go -- is
    still given a row. The position is what every other map table indexes by, so
    leaving the empty ones out would put every later map one place off for
    anyone reading the ordered export.

    `MapRepo` carries all four of these fields under the map's own name.
    """

    sections = (
        "MapMainNPC",
        "MapAFKtargetSide",
        "SceneTransitions",
        "SceneNPCnodes",
    )
    columns_from = "MapMainNPC"
    place = Place("Enemies")

    def build(self) -> None:
        npcs = self.section("MapMainNPC")
        sides = self.section("MapAFKtargetSide")
        transitions = self.section("SceneTransitions")
        nodes = self.section("SceneNPCnodes")

        lengths = {len(npcs), len(sides), len(transitions), len(nodes)}
        if len(lengths) != 1:
            self.version.problem(
                f"The map tables are not the same length ({sorted(lengths)}), so "
                f"which map a row belongs to cannot be read off its position"
            )

        for index in range(len(npcs)):
            self.add(
                str(index),
                MapScene(
                    map_index=index,
                    main_npc=_one(npcs, index),
                    afk_target_side=_first(sides, index),
                    transitions=self._transitions(index, transitions),
                    npc_nodes=_nodes(nodes, index),
                ),
            )

    def _transitions(self, index: int, transitions: Any) -> list[MapTransition]:
        """Where a map leads, with anything that is not a pair reported."""
        found: list[MapTransition] = []
        if index >= len(transitions):
            return found
        for position, entry in enumerate(transitions[index]):
            if not isinstance(entry, list) or len(entry) != TRANSITION_WIDTH:
                self.version.problem(
                    f"SceneTransitions[{index}] entry {position} is {entry!r}, "
                    f"not a map and a scene name"
                )
                continue
            scene = str(entry[1])
            if _is_blank(scene):
                # Both halves blank: a slot the game keeps and has not filled.
                continue
            where = str(entry[0])
            found.append(
                MapTransition(
                    to_map=int(where) if where.lstrip("-").isdigit() else None,
                    scene=entry[1],
                )
            )
        return found


def _is_blank(value: str) -> bool:
    """Whether a value is one of the game's words for nothing."""
    return value.strip().lower() in placeholder_names()


def _one(entries: Any, index: int) -> str:
    """A flat table's entry, with the game's blank read as nothing."""
    value = str(entries[index]) if index < len(entries) else ""
    return "" if value == BLANK else value


def _first(entries: Any, index: int) -> str:
    """A one-wide row's only value, with the game's blank read as nothing."""
    if index >= len(entries) or not entries[index]:
        return ""
    value = str(entries[index][0])
    return "" if value == BLANK else value


def _nodes(entries: Any, index: int) -> list[int]:
    """A map's interface nodes, with the game's `Na` read as none."""
    if index >= len(entries):
        return []
    return [int(one) for one in entries[index] if str(one) != NO_NODES]
