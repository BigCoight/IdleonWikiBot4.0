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
- **miniboss** and **enemy** (`SceneMonsterRepo`, `MonsterRepo`): every monster
  the map's own code spawns that fights: a miniboss where the game marks it one
  (``SpecialType`` ``a``), an enemy where it moves. Left out: the map's own enemy,
  a monster that is some map's enemy, skilling nodes, critters, a boss's part, a
  monster that stands still (a nest, a rune), and one named ``Error``.
- **vendor** (`VendorRepo`): the map has a vendor.
- **portal** (`MapRepo`): an exit into another world, by the world it leads to.
- **sprite** (`MapLayoutRepo`, `ScenePictureRepo`): every other actor's picture
  -- the first animation of each actor the layout places, then each picture the
  map's own code gives an actor (``Doggy``, ``Raft``) -- once each, with the
  picture's name spaced (``Hatrack2`` is ``Hatrack2``, ``Research_Desk``
  ``Research Desk``): the game has no display name for these. ``Module:Worlds``
  draws each, with a prompt for a note where ``Data:Worlds Notes`` names none.

Worship totems are ``Module:Worship``'s, which ``Module:Worlds`` reads by area.

A feature whose wiki picture is not the one ``Module:Worlds``' rule names carries it: ``file`` and
``link``, or ``noPicture`` where the wiki has none yet (`overrides/wiki/world_feature_pictures.toml`).
"""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.bosses.boss_rules_facts import BossRulesFacts
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.general.maps.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.maps.scene_monster_repo import SceneMonsterRepo
from idleonwikibot.repos.general.maps.scene_picture_repo import ScenePictureRepo
from idleonwikibot.repos.general.skills.skilling_node_repo import SkillingNodeRepo
from idleonwikibot.repos.items.vendors.vendor_repo import VendorRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.world_3.trapping.trapping_critter_repo import TrappingCritterRepo
from idleonwikibot.subjects.general.maps.area import PLACEHOLDERS

#: Layout actors that are the map itself, not something placed on it.
SCENERY_ONLY = frozenset({"Backgrounds", "StaticBG"})
#: The actor type the layout places NPCs as.
NPC_TYPE = "NPCs"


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


def _spawned(source: Source, monsters: Any, nodes: list[Any], critters: list[Any]) -> dict[int, list[dict[str, Any]]]:
    """Each map's fighting monsters spawned by its code, as features."""
    regular = {one.enemy for one in source.repo(MapRepo).as_list if one.enemy}
    skip = regular | {str(node.id) for node in nodes} | {str(one.internal_name) for one in critters} | {BOSS_PART}
    out: dict[int, list[dict[str, Any]]] = {}
    for one in source.repo(SceneMonsterRepo).as_list:
        monster = monsters.get(one.monster)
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
              critters: list[Any], spawned: list[dict[str, Any]], pictures: list[str],
              worlds_by_scene: dict[str, str]) -> list[dict[str, Any]]:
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
    out += [{"kind": "npc", "name": spaced(npc.name).strip()} for npc in placed]
    out += [{"kind": "node", "name": spaced(node.name).strip(), "skill": node.skill, "drop": source.item_name(str(node.id))}
            for node in here]
    out += [{"kind": "boss", "name": boss} for boss in bosses.get(int(one.id), [])]
    out += spawned
    out += [{"kind": "critter", "name": spaced(critter.display_name or critter.internal_name).strip(), "item": str(critter.internal_name)}
            for critter in critters if int(critter.map_index) == int(one.id)]
    if int(one.id) in vendors:
        out.append({"kind": "vendor"})
    for transition in one.transitions:
        world = worlds_by_scene.get(transition.scene)
        if world and world != str(one.world) and all(f.get("world") != world for f in out):
            out.append({"kind": "portal", "name": world, "world": world})
    npc_names = {npc.internal_name for npc in npcs}
    seen: set[str] = set()
    placed = [anim for actor in actors if actor.type_name not in SCENERY_ONLY and actor.type_name != NPC_TYPE
              for anim in actor.animations[:1]]
    for anim in placed + pictures:
        if anim and not anim.isdigit() and anim not in npc_names and anim not in seen:
            seen.add(anim)
            out.append({"kind": "sprite", "sprite": anim, "name": spaced(anim).strip()})
    return out


def _key(feature: dict[str, Any]) -> str:
    """A feature's key, as Module:Worlds and its notes name it."""
    kind = feature["kind"]
    if kind == "vendor":
        return "vendor"
    if kind == "portal":
        return f"portal {feature['name']}"
    return str(feature["sprite"] if kind == "sprite" else feature.get("name"))


@functools.cache
def _pictures() -> dict[tuple[str, str], dict[str, Any]]:
    """Each feature's wiki picture where the module's rule names another (`overrides/wiki/world_feature_pictures.toml`),
    by area and feature key: ``file`` and ``link``, or ``noPicture``."""
    found: dict[tuple[str, str], dict[str, Any]] = {}
    for entry in load("world_feature_pictures").get("picture", []):
        found[(str(entry["area"]), str(entry["feature"]))] = (
            {"noPicture": True} if entry.get("none") else
            {"file": str(entry["file"]) if "file" in entry else asset_file(str(entry["asset"])) or "",
             **({"link": str(entry["link"])} if "link" in entry else {})})
    return found


def _pictured(area: str, feature: dict[str, Any]) -> dict[str, Any]:
    return feature | _pictures().get((area, _key(feature)), {})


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
    pictures: dict[int, list[str]] = {}
    for picture in source.repo(ScenePictureRepo).as_list:
        pictures.setdefault(int(picture.map), []).append(picture.picture)
    worlds_by_scene = {map_.internal_name: str(map_.world) for map_ in source.repo(MapRepo).as_list}
    areas: list[dict[str, Any]] = []
    for one in source.repo(MapRepo).as_list:
        name = spaced(one.name).strip()
        if not name or name == one.internal_name or name in PLACEHOLDERS or one.internal_name == "Z":
            continue
        features = _features(source, one, name, layouts.by_key.get(one.internal_name), npcs, nodes, vendors, monsters,
                             bosses, critters, spawned.get(int(one.id), []), pictures.get(int(one.id), []),
                             worlds_by_scene)
        if features:
            areas.append({"map": int(one.id), "name": name, "features": [_pictured(name, f) for f in features]})
    return {"_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE}, "areas": areas}


class Worlds(Subject):
    """``Module:Worlds/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Worlds`` draws them itself."""

    place = Place("Maps")

    areas = Table("_areas_rows", key="name", notes=False)

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def _areas_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["areas"])
