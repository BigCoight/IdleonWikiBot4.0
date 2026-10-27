"""Where an enemy is: its map, its pages, its areas and what spawns it."""

from __future__ import annotations

from idleonwikibot.core.wiki.source import CHEST, Source
from idleonwikibot.models.enemies.enemy import Enemy
from idleonwikibot.models.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos._core.overrides import (
    difficulties,
    load,
    placeholder_names,
    worlds,
)
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.enemies.monster_map_repo import MonsterMapRepo
from idleonwikibot.repos.enemies.scene_spawn_facts import SceneSpawnFacts


def link(source: Source, key: str, page: str | None, skill: str) -> dict[str, str | None]:
    """Where a list of sources links a monster, and what it calls it.

    Its article where it has one. A skill node has none: it links its skill's
    Drops section and is labelled with the skill, as the item pages write it
    (``[[Mining#Drops|Mining Copper]]``, `skill_drops.toml`). A colosseum chest
    links its colosseum. A monster the game gives no name to is not labelled.
    """
    name = source.enemy_name(key)
    if page:
        return {"link": page, "label": page}
    skills = {str(one["afk_type"]): one for one in load("skill_drops")["skill"]}
    if skill in skills:
        return {"link": str(skills[skill]["page"]), "label": f"{skills[skill]['label']} {name}"}
    chest = CHEST.match(key)
    if chest is not None:
        names = [str(one) for one in load("colosseums")["names"]]
        at = int(chest.group(1)) - 1
        return {"link": f"Colosseum/{names[at]}" if 0 <= at < len(names) else None, "label": name}
    if name == key:
        return {"link": None, "label": None}
    return {"link": None, "label": name}


def enemy_places() -> dict[str, dict[str, str]]:
    """``enemy_pages.toml``: where the wiki places a monster the game places on no map."""
    return {str(one["monster"]): {k: str(v) for k, v in one.items() if k != "monster"}
            for one in load("enemy_pages").get("place", [])}


def titles() -> dict[str, str]:
    """``enemy_pages.toml``: monster id to the wiki's article title."""
    return {str(one["monster"]): str(one["title"]) for one in load("enemy_pages")["page"]}


def enemy_pages(source: Source, fought: list[Enemy]) -> dict[str, tuple[str, str]]:
    """Each monster's article and who titled it, for the monsters that have one."""
    titled = titles()
    letters = difficulties()
    later_bosses = {
        key for key, _ in source.repo(BossDetailRepo).items() if letters and not key.endswith(letters[0])
    }
    pages: dict[str, tuple[str, str]] = {}
    owner: dict[str, str] = {}
    for enemy in fought:
        key = str(enemy.internal_name)
        if key in titled:
            title = titled[key]
            by = "game" if title == source.enemy_name(key) else "wiki"
        else:
            # Outside the card order a monster has an article only where
            # `enemy_pages.toml` names it: its title may be another page's.
            if enemy.navigation is None:
                continue
            title, by = source.enemy_name(key), "game"
            if key in later_bosses or title == key:
                continue
        held = owner.get(title)
        if held is not None:
            # The one in the card order keeps the title.
            holder = source.repo(EnemyRepo).get(held)
            if enemy.navigation is None or (holder is not None and holder.navigation is not None):
                continue
            del pages[held]
        owner[title] = key
        pages[key] = (title, by)
    return pages


def enemy_areas(source: Source) -> dict[str, list[str]]:
    """Every map each monster is the AFK target of, in the game's map order."""
    blank = placeholder_names()
    found: dict[str, list[str]] = {}
    for entry in source.repo(MonsterMapRepo).as_list:
        name = str(entry.map.name)
        if name.strip().lower() in blank or name in {"Unused", "fillername"}:
            continue
        listed = found.setdefault(str(entry.enemy), [])
        if name not in listed:
            listed.append(name)
    return found


def enemy_spawned(source: Source) -> dict[str, tuple[list[str], str]]:
    """Each monster a map's scene script spawns: its maps in scene order, and the first one's world."""
    found: dict[str, tuple[list[str], str]] = {}
    for one in source.repo(SceneSpawnFacts).as_list:
        maps, world = found.setdefault(str(one.enemy), ([], str(one.world)))
        if str(one.map.name) not in maps:
            maps.append(str(one.map.name))
    return found


def world_of_crystal(crystal: str | None, rules: EnemyRules | None) -> str | None:
    """The world a crystal stands for: ``Crystal<n>`` spawns on world ``n``'s maps."""
    if crystal is None or rules is None:
        return None
    number = crystal.removeprefix(rules.crystal.prefix)
    names = worlds()
    return names[int(number)] if number.isdigit() and int(number) < len(names) else None
