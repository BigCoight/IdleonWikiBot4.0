"""Every map, joined from the tables that describe one."""

from __future__ import annotations

from idleonwikibot.facts.enemies.enemy_rules import ENEMY_RULES
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.general.maps.map import Map
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import ignored_enemies, maps_per_world, worlds
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.enemies.map_scene_repo import MapSceneRepo
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.general.maps.map_portal_repo import MapPortalRepo

#: The game's word for a map with no AFK monster. Towns, and the maps that are
#: interface rather than place.
NOTHING = "Nothing"


class MapRepo(Repository[Map]):
    """Every map slot, keyed by internal name, with what each table adds.

    Three tables hold a third of a map each -- the names, the portal costs, the
    scene tables -- all keyed by the map's position, so published apart a reader
    wanting one map opens three files and joins them by an index none of them
    explains. This is that join, done once.

    **The index is the map, and that is established rather than assumed.** The
    game's own code reads ``MapAFKtarget.indexOf(<monster>)`` straight into
    ``MapDetails[that]``; the seven maps ``MapName`` calls a Town are exactly the
    seven whose AFK monster is ``Nothing``; and 64 rows of ``MapMainNPC`` name an
    NPC whose actor is compiled into the map file ``MapName`` gives at the same
    index. Every one of those holds at offset zero and at no neighbouring offset.
    The evidence is in `overrides/names/repo_identity.toml`.

    ``MapAFKtarget`` is read here and in `MonsterMapRepo`, deliberately. That
    repository keys by monster and answers *which map is this enemy on*; this one
    keys by map and answers *what is on this map*. One fact, two questions, and
    a reader has one or the other in hand.
    """

    targets = Section(Texts, "MapAFKtarget", one=True)
    place = Place("Maps")
    ts_keyed = True

    maps: MapNameRepo
    portals: MapPortalRepo
    #: None for a build older than `MapMainNPC`; see `Repository.optional_dependencies`.
    scenes: MapSceneRepo | None

    def build(self) -> None:
        targets = self.targets.values
        names = worlds()
        per_world = maps_per_world()
        rules = self.fact(ENEMY_RULES)
        if rules is not None and rules.crystal.maps_per_world != per_world:
            self.version.problem(
                f"enemy_tables says {per_world} maps a world; the crystal rule divides by "
                f"{rules.crystal.maps_per_world}"
            )
        rooms = self._side_rooms()
        for entry in self.maps.as_list:
            index = int(entry.id)
            portals = self.portals.get(str(index))
            scene = self.scenes.get(str(index)) if self.scenes else None
            world = index // per_world
            if world >= len(names) and not self.maps.is_placeholder(entry.internal_name, entry):
                self.version.problem(
                    f"map {index} ({entry.internal_name}) is in world {world + 1} by "
                    f"enemy_tables' {per_world} maps a world, which names {len(names)} worlds"
                )
            enemy = self._enemy(targets, index)
            # `ignored_enemies` claims none of its monsters is one a player fights on a map.
            if enemy in ignored_enemies():
                self.version.problem(
                    f"map {index} ({entry.internal_name}) is fought for {enemy}, "
                    "which enemy_tables' ignored_enemies says no player fights"
                )
            self.add(
                entry.internal_name,
                Map(
                    id=index,
                    internal_name=entry.internal_name,
                    name=entry.name,
                    world=names[world] if world < len(names) else "",
                    enemy=enemy,
                    portal_requirements=(
                        portals.portal_requirements if portals else []
                    ),
                    max_on_screen=portals.max_on_screen if portals else 0,
                    main_npc=scene.main_npc if scene else "",
                    afk_target_side=scene.afk_target_side if scene else "",
                    transitions=scene.transitions if scene else [],
                    npc_nodes=scene.npc_nodes if scene else [],
                    side_rooms=[rooms[one.scene] for one in (scene.transitions if scene else []) if one.scene in rooms],
                ),
            )

    def _side_rooms(self) -> dict[str, str]:
        """Each side room's name by its scene: a map whose every exit names no map."""
        if self.scenes is None:
            return {}
        scenes = {str(entry.internal_name) for entry in self.maps.as_list}
        out: dict[str, str] = {}
        for entry in self.maps.as_list:
            scene = self.scenes.get(str(int(entry.id)))
            if scene is not None and scene.transitions and all(one.scene not in scenes for one in scene.transitions):
                out[str(entry.internal_name)] = str(entry.name)
        return out

    def is_placeholder(self, key: str, value: Map) -> bool:
        """The 161 padding slots, all named ``Z``.

        Keyed, they would collide with each other and one real map would
        arbitrarily win. Kept in the ordered view, because the position is the
        index every other map table joins on -- the same rule `MapNameRepo`
        applies, and it has to stay the same rule or the two orders diverge.
        """
        return self.maps.is_placeholder(key, value)  # type: ignore[arg-type]

    def _enemy(self, targets: list[str], index: int) -> str:
        """The monster a character left here fights, or nothing.

        A map past the end of ``MapAFKtarget`` is reported rather than given an
        empty monster: the tables are the same length on every build this reads,
        so one that is not means the join this repository rests on has moved.
        """
        if index < len(targets):
            value = str(targets[index])
            return "" if value == NOTHING else value
        self.version.problem(
            f"MapAFKtarget holds {len(targets)} entries and MapName reaches "
            f"{index}, so that map is given no monster"
        )
        return ""
