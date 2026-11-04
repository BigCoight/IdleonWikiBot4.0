"""``Module:Worlds/data.json``: what the game places in each area.

Each named area (as ``Module:Area`` names it, `MapRepo`) with its features, in
this order:

- **enemy** (`MapRepo.enemy`, `MonsterRepo`): the monster a character left on
  the map fights, by its display name; none where that monster is the map's
  skilling node (a mining map's ore).
- **npc** (`NpcRepo`): every NPC the game places on the map, in the order the
  map's layout places them (`MapLayoutRepo`), the rest after by name.
- **node** (`SkillingNodeRepo`): every skilling node the map's characters work:
  its name, its skill, and the item it yields.
- **boss** (`BossRulesFacts`, `BossDetailRepo`, `MonsterRepo`): the world boss
  fought on the map, by its display name.
- **critter** (`TrappingCritterRepo`): every trapping critter of the map.
- **miniboss** and **enemy** (`SceneMonsterRepo`, `MonsterRepo`): every fishing spot
  the map's own code places, as an enemy row like a fishing map's own; and every monster
  the map's own code spawns that fights: a miniboss where the game marks it one
  (``SpecialType`` ``a``), an enemy where it moves. Left out: the map's own enemy,
  a monster that is some map's enemy, skilling nodes, critters, a boss's part, a
  monster that stands still (a nest, a rune), and one named ``Error``.
- **vendor** (`VendorRepo`): the map has a vendor.
- **portal** (`MapRepo`): an exit into another world, by the world it leads to, with the
  heading the Worlds page gives that world (``section``); and an exit into a side room
  (`Map.side_rooms`), by the room's name, its own heading (``area``). Each names the exit
  it is (``exit``, the map's transition), whose picture the **portals** table holds.

Each area names its world by ``world`` (counted from 1) and the heading the Worlds page gives that
world (``section``), so ``Module:Worlds`` draws a whole world from one call.

The **stations** table (`MapStationRepo`, `StationPicture`) holds what a player clicks on each map:
its name from its click, its NPC where it is one's (an NPC row's ``id`` is its picture), and the wiki
file holding its sprite. ``Module:Worlds`` draws each map's beside its features.

The **portals** table (`PortalAnimationRepo`, `PortalPicture`) holds each exit's portal picture by the
exit (``row``, ``map:exit``): the wiki file holding the animation the game draws that portal with.

Worship totems are ``Module:Worship``'s, which ``Module:Worlds`` reads by area.

Every name, link and picture the wiki gives a row beyond the game's is the wiki's own
(``Module:Worlds/names.json``): the bot publishes none.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.world_stations import PortalPicture, StationPicture
from idleonwikibot.core.wiki.world_titles import world_section
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.general.maps.map import Map
from idleonwikibot.repos._core.places import Place, world_names
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.bosses.boss_rules_facts import BossRulesFacts
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.general.maps.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.maps.map_station_repo import MapStationRepo
from idleonwikibot.repos.general.maps.portal_animation_repo import PortalAnimationRepo
from idleonwikibot.repos.general.maps.scene_monster_repo import SceneMonsterRepo
from idleonwikibot.repos.general.skills.skilling_node_repo import SkillingNodeRepo
from idleonwikibot.repos.items.vendors.vendor_repo import VendorRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.world_3.trapping.trapping_critter_repo import TrappingCritterRepo
from idleonwikibot.subjects.general.maps.area import PLACEHOLDERS


def _bosses(source: Source, monsters: Any) -> dict[int, list[str]]:
    """Each map's world bosses by display name: a fight's map and its boss's monster.

    ``BossDetails`` holds a boss once per difficulty, the fights in order, so a
    fight's first entry follows every earlier fight's difficulties.
    """
    details = source.repo(BossDetailRepo).as_list
    out: dict[int, list[str]] = {}
    for rules in source.repo(BossRulesFacts).as_list:
        first = 0
        for fight in sorted(rules.fights, key=lambda one: one.boss):
            at, first = first, first + fight.difficulties
            if fight.map is None or at >= len(details):
                continue
            monster = monsters.get(details[at].internal_name)
            if monster is not None:
                out.setdefault(int(fight.map), []).append(spaced(monster.name).strip())
    return out


#: A monster id the code spawns that is a boss fight's part, not a monster of its own.
BOSS_PART = "BossPart"
#: The name the game gives a monster that is a placeholder.
PLACEHOLDER = "Error"
#: The game's mark for a miniboss, `MonsterDefinitions`' ``SpecialType``.
MINIBOSS = "a"
#: The AFK type of a monster that fights.
FIGHTING = "FIGHTING"
#: The AFK type of a fishing spot.
FISHING = "FISHING"
#: The game's padding mark: the name of a padding map slot, and the AFK target of a filler map
#: no exit leads to (``NOTHINGLOL``, "How Did u get here").
PADDING = "Z"


def _spawned(source: Source, monsters: Any, nodes: list[Any], critters: list[Any]) -> dict[int, list[dict[str, Any]]]:
    """Each map's fighting monsters spawned by its code, as features."""
    regular = {one.enemy for one in source.repo(MapRepo).as_list if one.enemy}
    skip = regular | {str(node.id) for node in nodes} | {str(one.internal_name) for one in critters} | {BOSS_PART}
    out: dict[int, list[dict[str, Any]]] = {}
    for one in source.repo(SceneMonsterRepo).as_list:
        monster = monsters.get(one.monster)
        if monster is not None and monster.afk_type == FISHING:
            out.setdefault(int(one.map), []).append({"kind": "enemy", "name": spaced(monster.name).strip()})
            continue
        if one.monster in skip or monster is None or spaced(monster.name).strip() == PLACEHOLDER or monster.afk_type != FIGHTING:
            continue
        miniboss = monster.special_type == MINIBOSS
        if not miniboss and not monster.move_speed:
            continue
        features = out.setdefault(int(one.map), [])
        if all(feature["name"] != spaced(monster.name).strip() for feature in features):
            features.append({"kind": "miniboss" if miniboss else "enemy", "name": spaced(monster.name).strip()})
    return out


def _features(source: Source, one: Any, name: str, layout: Any, npcs: list[Any],
              nodes: list[Any], vendors: set[int], monsters: Any, bosses: dict[int, list[str]],
              critters: list[Any], spawned: list[dict[str, Any]],
              maps_by_scene: dict[str, Map]) -> list[dict[str, Any]]:
    """One area's features, in the order the module draws them."""
    out: list[dict[str, Any]] = []
    here = [node for node in nodes if name in (spaced(area).strip() for area in node.areas)]
    if one.enemy and one.enemy not in {str(node.id) for node in here}:
        monster = monsters.get(one.enemy)
        if monster is not None:
            out.append({"kind": "enemy", "name": spaced(monster.name).strip()})
    actors = sorted(layout.actors.values(), key=lambda actor: actor.instance) if layout is not None else []
    order = {anim: at for at, actor in enumerate(actors) for anim in actor.animations[:1]}
    placed = [npc for npc in npcs if any(place.internal_name == one.internal_name for place in npc.derived_maps)]
    placed.sort(key=lambda npc: (order.get(npc.internal_name, len(order)), npc.name))
    out += [{"kind": "npc", "name": spaced(npc.name).strip(), "id": npc.internal_name} for npc in placed]
    out += [{"kind": "node", "name": spaced(node.name).strip(), "skill": node.skill, "drop": source.item_name(str(node.id))}
            for node in here]
    out += [{"kind": "boss", "name": boss} for boss in bosses.get(int(one.id), [])]
    out += [feature for feature in spawned if feature not in out]
    out += [{"kind": "critter", "name": spaced(critter.display_name or critter.internal_name).strip(), "item": str(critter.internal_name)}
            for critter in critters if int(critter.map_index) == int(one.id)]
    if int(one.id) in vendors:
        out.append({"kind": "vendor"})
    leads = [maps_by_scene.get(transition.scene) for transition in one.transitions]
    for at, to in enumerate(leads):
        if to is None:
            continue
        world = str(to.world)
        if world != str(one.world) and all(f.get("world") != world for f in out):
            out.append({"kind": "portal", "name": world, "world": world, "section": world_section(world), "exit": at})
    for room in dict.fromkeys(spaced(room).strip() for room in one.side_rooms):
        into = next((at for at, to in enumerate(leads) if to is not None and spaced(to.name).strip() == room), None)
        out.append({"kind": "portal", "name": room, "area": room, "section": room, "exit": into})
    return out


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Every named area's features."""
    monsters = source.repo(MonsterRepo)
    npcs = source.repo(NpcRepo).as_list
    nodes = source.repo(SkillingNodeRepo).as_list
    vendors = {int(one.map_index) for one in source.repo(VendorRepo).as_list}
    layouts = source.repo(MapLayoutRepo)
    bosses = _bosses(source, monsters)
    critters = source.repo(TrappingCritterRepo).as_list
    spawned = _spawned(source, monsters, nodes, critters)
    maps_by_scene = {map_.internal_name: map_ for map_ in source.repo(MapRepo).as_list}
    areas: list[dict[str, Any]] = []
    for one in source.repo(MapRepo).as_list:
        name = spaced(one.name).strip()
        if not name or name == one.internal_name or name in PLACEHOLDERS or PADDING in (one.internal_name, one.enemy):
            continue
        features = _features(source, one, name, layouts.by_key.get(one.internal_name), npcs, nodes, vendors, monsters,
                             bosses, critters, spawned.get(int(one.id), []),
                             maps_by_scene)
        world = one.world
        areas.append({"map": int(one.id), "name": name, "world": world_names().index(world) + 1 if world in world_names() else 0,
                      "section": world_section(world), "features": features})
    return {"_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE}, "areas": areas}


class Worlds(Subject):
    """``Module:Worlds/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Worlds`` draws them itself."""

    place = Place("Maps")

    areas = Table("areas_rows", key="name", notes=False)
    stations = Table(MapStationRepo, key="picture", row=StationPicture, order="map", notes=False)
    portals = Table(PortalAnimationRepo, key="row", row=PortalPicture, where="picked", notes=False)

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def areas_rows(self) -> list[dict[str, Json]]:
        return list(self._found()["areas"])
