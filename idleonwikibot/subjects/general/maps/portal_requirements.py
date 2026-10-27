"""``Module:PortalRequirements/data.json``: every area's targets and the kills its exits ask for.

Per world, the areas in the game's order, each with:

- **its kind**, its target's skill (`MonsterRepo` ``afk_type``): a monster area,
  a mine, a fishing spot, ...;
- **its targets**: a monster area's monster (`MapRepo` ``enemy``), a mine's
  node and its side node (``afk_target_side``), a fishing spot's fish (the pool
  its target names, `FishingPoolRepo`);
- **how many monsters it holds** (``max_on_screen``), for a monster area;
- **its exits** (`MapExitRepo`), each with the area it leads to and the kills
  its portal asks for, 0 for an open one. **The way back is left out**: an exit
  to an area whose own exit into this one asks for kills is the way the player
  came, and an exit to a map that is no area (a town) is too, unless it asks for
  kills. An exit whose destination no map has is kept only where it asks for
  kills, without a destination. **An exit a character lock guards is kept**
  wherever it leads;
- **its character lock** (`MapCharacterLockRepo`): how many characters must each
  clear the area before its first portal opens, and where that portal leads.

An area is a map with a target; towns and the character screen are not.
**Areas are listed in walking order**: per world, from its first area in the
game's order, each area followed by the areas its exits lead to, the exit
asking the most kills first (a side branch before the way on); an area no walk
reaches starts a walk of its own, in the game's order.

A world's areas are declared as the page's own templates: a table a kind,
each area a row call. The keys the unconverted ``Module:PortalRequirements``
reads are published beside them until nothing reads them.
"""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.general.maps.map_character_lock_repo import MapCharacterLockRepo
from idleonwikibot.repos.general.maps.map_exit_repo import MapExitRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.world_2.fishing.fishing_pool_repo import FishingPoolRepo
from idleonwikibot.subjects.general.maps.area import PLACEHOLDERS

#: The portal a character lock holds shut: the map's first.
LOCKED_PORTAL = pending(0)

#: What a target that is no target is written as.
NONE = ("", "_", "Blank")


def _areas(source: Source) -> list[dict[str, Any]]:
    monsters = source.repo(MonsterRepo)
    pools: dict[str, list[str]] = defaultdict(list)
    for fish in sorted(source.repo(FishingPoolRepo).as_list, key=lambda fish: (str(fish.pool), fish.slot)):
        name = source.item_name(str(fish.fish))
        if name not in pools[str(fish.pool)]:
            pools[str(fish.pool)].append(name)
    maps = source.repo(MapRepo).as_list
    exits: dict[int, list[Any]] = defaultdict(list)
    for leaving in source.repo(MapExitRepo).as_list:
        exits[leaving.map].append(leaving)
    gated_into = {(way.map, way.to_map) for group in exits.values() for way in group if way.requirement is not None}
    locks = {int(key): int(one.characters) for key, one in source.repo(MapCharacterLockRepo).items()}

    # A map the game names a placeholder (``fillername``) is not one a player reaches.
    areas = {int(one.id) for one in maps if str(one.enemy) not in NONE and monsters.get(str(one.enemy)) is not None
             and str(one.name) not in PLACEHOLDERS}
    out = []
    for one in maps:
        target = monsters.get(str(one.enemy))
        if int(one.id) not in areas or target is None:
            continue
        kind = str(target.afk_type)
        if kind == "FISHING":
            targets = pools.get(str(one.enemy), [spaced(target.name)])
        else:
            targets = [spaced(target.name)]
            side = monsters.get(str(one.afk_target_side))
            if kind != "FIGHTING" and side is not None:
                targets.append(spaced(side.name))
        leads = []
        for way in sorted(exits.get(int(one.id), []), key=lambda way: way.exit):
            locked = locks.get(int(one.id)) if way.portal_id == LOCKED_PORTAL else None
            if locked is None and way.to_map is not None and (way.to_map, int(one.id)) in gated_into:
                continue
            if locked is None and way.requirement is None and (way.to_map is None or way.to_map not in areas):
                continue
            leads.append({
                "to": spaced(maps[way.to_map].name) if way.to_map is not None else None,
                "kills": way.requirement or 0,
                **({"characters": locked} if locked else {}),
            })
        out.append({
            "map": int(one.id), "name": spaced(one.name), "world": spaced(one.world), "kind": kind,
            "targets": targets, "amount": one.max_on_screen if kind == "FIGHTING" else None, "exits": leads,
        })
    return out


def _walked(areas: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The areas in walking order, world by world."""
    by_name = {one["name"]: one for one in areas}
    seen: set[int] = set()
    out: list[dict[str, Any]] = []

    def walk(area: dict[str, Any]) -> None:
        stack = [area]
        while stack:
            one = stack.pop()
            if one["map"] in seen:
                continue
            seen.add(one["map"])
            out.append(one)
            onward = [by_name[way["to"]] for way in sorted(one["exits"], key=lambda way: way["kills"])
                      if way["to"] in by_name and by_name[way["to"]]["world"] == one["world"]
                      and by_name[way["to"]]["map"] != one["map"]]
            stack.extend(onward)

    for world in dict.fromkeys(one["world"] for one in areas):
        for one in areas:
            if one["world"] == world:
                walk(one)
    return out


#: The table each kind of area goes in, in order, and the skill a skilling
#: table's rows name.
KINDS = (
    ("FIGHTING", "Monster areas", None),
    ("MINING", "Mining areas", "Mining"),
    ("CHOPPIN", "Choppin areas", "Choppin"),
    ("FISHING", "Fishing areas", "Fishing"),
    ("CATCHING", "Catching areas", "Catching"),
    ("SPELUNKING", "Spelunking areas", "Spelunking"),
)


class PortalRequirements(Subject):
    """Every area's portal requirements, through the page's own row templates."""

    place = Place("Maps")

    # One world's areas (world=): a table each kind, monster areas first, each
    # opened by Template:PortalRequirementsTable/head (collapsed= is the call's)
    # and an area a /row call. A target the wiki names otherwise is a note's
    # name= on its targets list ("Plat" is "Platinum Node").
    world = Table("area_rows", key="map", filters=("world",))

    def area_rows(self) -> list[dict[str, Any]]:
        areas = _walked(_areas(self.source))
        out = []
        for kind, title, skill in KINDS:
            for one in areas:
                if one["kind"] != kind:
                    continue
                out.append({
                    "map": one["map"], "world": one["world"], "kind": kind, "kind_title": title, "area": one["name"],
                    "targets": [{"target": target} for target in one["targets"]], "skillname": skill,
                    "mob_amount": figure(one["amount"]) if skill is None and one["amount"] is not None else None,
                    "reqs": [figure(way["kills"]) for way in one["exits"]],
                    "leads": [way["to"] or "NULL" for way in one["exits"]],
                    "characters": next((way["characters"] for way in one["exits"] if "characters" in way), None),
                    "characters_to": next((way["to"] for way in one["exits"] if "characters" in way), None)
                    if len(one["exits"]) > 1 else None,
                })
        return out
