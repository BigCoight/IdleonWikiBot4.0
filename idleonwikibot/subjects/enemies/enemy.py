"""``Module:Enemy/data.json``: every fighting monster, its stats, places and drops.

One row per monster the game fights (``afkType`` FIGHTING) and per other
monster that drops anything (skill nodes, colosseum chests), keyed by its
internal id, and the shared drop tables once each. A monster with no article
still says where a list of sources links it (``link``, ``label``):

- **Stats** (`EnemyRepo`): attack, health, defence, speed, EXP, respawn; the
  accuracy it takes to hit it 5% and 100% of the time, and its Weakness, both
  by the game's rules (`TempestDropsFacts`, `WindwalkerRulesFacts`); and the
  defence at which its hit does nothing, by the game's damage rule
  (`EnemyRulesFacts`).
- **Scaled**: ``crystal`` or ``player`` where the game rewrites the stats when
  it spawns the monster (`EnemyRulesFacts`); the numbers are then the base.
- **Places**: the first map the game names the monster the AFK target of is
  its area, and the rest are ``alsoAreas``. A monster on no map takes its
  world from its card set's crystal: ``Crystal<n>`` is world ``n``.
- **Crystal**: for a monster whose world has one, the crystal it can spawn
  and that crystal's stats, which are the monster's own times the game's
  multipliers.
- **Card**, and **navigation**: the card sets in the game's order, stepping
  over any monster with no article.
- **Drops**: the monster's list as the game splices it, with each quest gate
  resolved to the NPC and quest that offer it; a shared table is a reference
  into ``tables`` with its chance and rolls.
- **Class drops**: what a kill gives the Death Bringer, the Wind Walker and the
  Arcane Cultist, by the game's rules (`ClassDropsFacts`, `TempestDropsFacts`),
  only where the game gives them; and on the Parchment monster, the Royal
  Guardian's Parchment and every other class's (`RoyalParchmentDropsFacts`).
- **Bosses**: a boss monster's health, defence and EXP are the fight's
  (`BossDetailRepo`, `BossRulesFacts`), not ``MonsterDefinitions``', which no
  fight reads; the Emperor's health is its first showdown's (``scaled``
  ``showdowns``), and his defence and EXP, which the fight takes from
  Kattlekruk's slot, are left out. A boss's hits are not one attack, so it has
  none, and no coins, Weakness or Master Classes drops: its kill is its
  handler's, never a monster's. A difficulty the door does not offer has no
  row. The items a kill adds once, after rolling its list, are gated
  ``per_kill``.

**The article** is the game's name for a monster in the card order, or the
title `overrides/tables/enemy_pages.toml` gives; a monster outside the card
order has one only where that file names it, since its name may be another
page's (an item's, an area's). A boss difficulty past the first has none (the
bosses are drawn elsewhere), nor a second monster sharing a title, where the
one in the card order keeps it.

**A monster no map fights is placed by the scene that spawns it** (`SceneSpawnFacts`),
where the wiki places it nowhere: Verminous in the Royal Castle's cellar.

**A monster the game places on no map takes the wiki's place for it.**
Minibosses, the Rift's and the Caverns' monsters and the event monsters are
spawned by their maps' own scripts, which no table records. Their area and
world, and the article's own words for where they appear, are the wiki's
answers, recorded in `enemy_pages.toml` and marked ``placedBy: wiki``.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.animation_files import wiki_file_of
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.overrides import (
    crystals,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.enemies.enemy_rules import EnemyRules as EnemyRulesRepository
from idleonwikibot.repos.enemies.enemy_rules_facts import EnemyRulesFacts
from idleonwikibot.subjects.enemies.enemy_drops import (
    class_drops,
    enemy_code_drops,
    enemy_coins,
    enemy_drops,
)
from idleonwikibot.subjects.enemies.enemy_places import (
    enemy_areas,
    enemy_pages,
    enemy_places,
    enemy_spawned,
    link,
    titles,
    world_of_crystal,
)
from idleonwikibot.subjects.enemies.enemy_stats import (
    boss_facts,
    enemy_stats,
    enemy_weakness,
)

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("Enemies")

#: The only monsters with a row: the ones a player fights.
FIGHTING = "FIGHTING"


def enemy_rows(source: Source) -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    """Every fighting monster's row, and the shared tables' rows by table."""
    rules = source.repo(EnemyRulesRepository).only(EnemyRulesFacts)
    # Every monster that fights, and every other one that drops anything (skill
    # nodes, colosseum chests): the shared tables' sources are all of them.
    fought = [
        enemy for enemy in source.repo(EnemyRepo).as_list
        if enemy.details is not None and (
            str(enemy.details.afk_type) == FIGHTING or str(enemy.internal_name) in titles()
            or any(float(one.chance) > 0 for one in (enemy.drops.drops if enemy.drops else []))
        )
    ]
    pages = enemy_pages(source, fought)
    areas = enemy_areas(source)
    spawned = enemy_spawned(source)
    wiki_places = enemy_places()
    cards = {str(card.monster): card for _, card in source.repo(CardRepo).items()}
    by_set = crystals()
    code = enemy_code_drops(rules, source)
    enemies = source.repo(EnemyRepo)
    player_scaled = set(rules.player_scaled.monsters) if rules else set()
    fights, unfought = boss_facts(source)
    fought = [enemy for enemy in fought if str(enemy.internal_name) not in unfought]

    def page_of(key: str | None, step: str) -> str | None:
        """The nearest neighbour with an article, walking the card order."""
        seen: set[str] = set()
        while key and key not in seen:
            seen.add(key)
            if key in pages:
                return pages[key][0]
            found = enemies.get(key)
            walk = found.navigation if found is not None else None
            key = getattr(walk, step) if walk is not None else None
        return None

    rows: list[dict[str, Any]] = []
    for enemy in fought:
        key = str(enemy.internal_name)
        details = enemy.details
        assert details is not None
        walk = enemy.navigation
        card = cards.get(key)
        crystal_id = by_set.get(str(card.category)) if card is not None else None
        places = areas.get(key, [])
        placed = wiki_places.get(key, {})
        world = (
            str(enemy.map_data.world) if enemy.map_data is not None
            else world_of_crystal(key if key.startswith(rules.crystal.prefix) else crystal_id, rules)
            if rules is not None else None
        )
        # A monster no map fights and the wiki places nowhere: the maps whose scene spawns it.
        if not places and not placed and key in spawned:
            places, world = spawned[key][0], world or spawned[key][1]
        coins = enemy_coins(enemy)
        attack = float(details.damages[0]) if details.damages else 0.0
        scaled = (
            "crystal" if rules and key.startswith(rules.crystal.prefix)
            else "player" if key in player_scaled else None
        )
        boss = fights.get(key)
        stats = (
            enemy_stats(None, boss["health"], boss["defence"], boss["exp"], source) if boss is not None
            else enemy_stats(attack, float(details.monster_hp_total), float(details.defence),
                        float(details.exp_given), source)
        )
        drops = enemy_drops(enemy.drops.drops if enemy.drops else [], source) + code.get(key, [])
        if boss is not None:
            scaled = boss["scaled"]
            # A boss's reward is its kill handler's, never `MonsterKill`'s: the
            # actors hit are its parts, so the Master Classes' roll and the
            # Weakness, which read a killed monster's coins, never see it.
            coins = None
            for drop in drops:
                if drop.get("item") in boss["once"]:
                    drop["gate"] = {**drop.get("gate", {}), "condition": "per_kill"}
        title = pages.get(key)
        row: dict[str, Any] = {
            "id": key,
            "name": source.enemy_name(key) if title is None or title[1] == "game" else title[0],
            "page": title[0] if title else None,
            "titledBy": title[1] if title else None,
            "skill": str(details.afk_type),
            **link(source, key, title[0] if title else None, str(details.afk_type)),
            "category": str(card.category) if card is not None else None,
            "world": world or placed.get("world"),
            "area": places[0] if places else placed.get("area"),
            "alsoAreas": places[1:],
            "where": placed.get("where"),
            "placedBy": "wiki" if placed and not places and (placed.get("area") or not world) else "game",
            "speed": float(details.move_speed),
            "respawn": float(details.respawn_time),
            **stats,
            "scaled": scaled,
            "coins": coins,
            "weakness": enemy_weakness(coins, source),
            "card": (
                {"item": f"Cards{card.id}", "name": source.card_name(f"Cards{card.id}"),
                 "effect": str(card.effect), "bonus": float(card.bonus)}
                if card is not None else None
            ),
            "prev": page_of(walk.prev, "prev") if walk is not None else None,
            "next": page_of(walk.next, "next") if walk is not None else None,
            "drops": drops,
            # A kill: skill nodes and chests are not killed.
            "classDrops": class_drops(enemy, source) if str(details.afk_type) == FIGHTING and boss is None else [],
        }
        if rules is not None and walk is not None and walk.has_crystal and crystal_id:
            rule = rules.crystal
            row["crystal"] = {
                "id": crystal_id,
                "page": pages.get(crystal_id, (None, None))[0],
                **enemy_stats(attack * float(rule.damage), row["health"] * float(rule.hp),
                         row["defence"] * float(rule.defence), row["exp"] * float(rule.exp), source),
                "expBonus": rule.exp_bonus,
                "coins": coins * float(rule.coins) if coins is not None else None,
            }
        rows.append(row)
    tables = {
        str(name): enemy_drops(list(table.drops), source)
        for name, table in source.repo(DropTableRepo).items()
    }
    return rows, tables


#: The dropped coin's spin, as the export writes it.
COIN_SPIN = "Scenery/Sprites/ItemDrop/Coins.gif"

#: The Special Talent Book's picture in the game.
TALENT_BOOK = "assets/data/TalentBook1.png"


def enemy_data(source: Source, version: str) -> DataPage:
    """The monsters and the shared drop tables."""
    rows, tables = enemy_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "enemies": len(rows),
            "pages": sum(1 for one in rows if one["page"]),
            "tables": len(tables),
        },
        "enemies": rows,
        "tables": tables,
        # The pictures a drop row draws that are not the drop's own: the dropped
        # coin's spin and the Special Talent Book, each the wiki file of the game's.
        "pictures": {
            "coin": wiki_file_of(COIN_SPIN) or "",
            "talentBook": asset_file(TALENT_BOOK) or "",
        },
    }
    text = json.dumps(payload, ensure_ascii=False, indent=1, allow_nan=False)
    return DataPage(
        title="Module:Enemy/data.json",
        text=text + "\n",
        content_model=JSON_MODEL,
        filename="Enemy-data.json",
    )
