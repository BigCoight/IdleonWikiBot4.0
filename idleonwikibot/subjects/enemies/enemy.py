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

from idleonwikibot.core.wiki import drops as drop_rows
from idleonwikibot.core.wiki.animation_files import wiki_file_of
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import CHEST, Source
from idleonwikibot.facts.enemy.boss_rules import BOSS_RULES
from idleonwikibot.facts.enemy.class_drops import CLASS_DROPS
from idleonwikibot.facts.enemy.enemy_rules import ENEMY_RULES
from idleonwikibot.facts.misc.tempest_drops import TEMPEST_DROPS
from idleonwikibot.facts.misc.windwalker_rules import WINDWALKER_RULES
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models.enemies.drop import Drop
from idleonwikibot.models.enemies.enemy import Enemy
from idleonwikibot.models.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos._core.overrides import (
    bosses,
    crystals,
    difficulties,
    load,
    placeholder_names,
    worlds,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import published
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.enemies.enemy_rules import EnemyRules as EnemyRulesRepository
from idleonwikibot.repos.enemies.monster_map_repo import MonsterMapRepo
from idleonwikibot.repos.enemies.scene_spawn_facts import SceneSpawnFacts
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.talents.family_bonuses.game_class_repo import GameClassRepo
from idleonwikibot.repos.world_6.compass.compass_rules import CompassRules
from idleonwikibot.repos.world_6.royal_armory.royal_armory_rules import RoyalArmoryRules
from idleonwikibot.repos.world_6.royal_armory.royal_parchment_drops_facts import (
    RoyalParchmentDropsFacts,
)

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("Enemies")

#: The only monsters with a row: the ones a player fights.
FIGHTING = "FIGHTING"

#: What the game names a monster's money drop.
COIN = "COIN"


def _link(source: Source, key: str, page: str | None, skill: str) -> dict[str, str | None]:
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


def _places() -> dict[str, dict[str, str]]:
    """``enemy_pages.toml``: where the wiki places a monster the game places on no map."""
    return {str(one["monster"]): {k: str(v) for k, v in one.items() if k != "monster"}
            for one in load("enemy_pages").get("place", [])}


def _titles() -> dict[str, str]:
    """``enemy_pages.toml``: monster id to the wiki's article title."""
    return {str(one["monster"]): str(one["title"]) for one in load("enemy_pages")["page"]}


def _pages(source: Source, fought: list[Enemy]) -> dict[str, tuple[str, str]]:
    """Each monster's article and who titled it, for the monsters that have one."""
    titled = _titles()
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


def _areas(source: Source) -> dict[str, list[str]]:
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


def _spawned(source: Source) -> dict[str, tuple[list[str], str]]:
    """Each monster a map's scene script spawns: its maps in scene order, and the first one's world."""
    found: dict[str, tuple[list[str], str]] = {}
    for one in source.repo(SceneSpawnFacts).as_list:
        maps, world = found.setdefault(str(one.enemy), ([], str(one.world)))
        if str(one.map.name) not in maps:
            maps.append(str(one.map.name))
    return found


def _world_of_crystal(crystal: str | None, rules: EnemyRules | None) -> str | None:
    """The world a crystal stands for: ``Crystal<n>`` spawns on world ``n``'s maps."""
    if crystal is None or rules is None:
        return None
    number = crystal.removeprefix(rules.crystal.prefix)
    names = worlds()
    return names[int(number)] if number.isdigit() and int(number) < len(names) else None


def _coins(enemy: Enemy) -> float | None:
    """The monster's coin drop, which the game's class drops and Weakness read."""
    table = enemy.drops
    if table is None or not table.drops or table.drops[0].item != COIN:
        return None
    return float(table.drops[0].quantity)


def _gate(drop: Drop, source: Source) -> dict[str, str] | None:
    """What a drop waits on: the NPC and quest that offer it, or the game's condition."""
    if not drop.quest_link:
        return None
    found = source.quest(drop.quest_link)
    if found is None:
        return {"text": str(drop.quest_link)}
    npc, title = found
    return {"npc": npc, "quest": title}


def drop_row(drop: Drop, source: Source) -> dict[str, Any] | None:
    """One drop as the page draws it, or None for a row that never drops."""
    chance = float(drop.chance)
    if chance <= 0:
        return None
    row: dict[str, Any] = {"kind": str(drop.kind), "chance": chance}
    if drop.kind is DropKind.SubTable:
        row.update(table=str(drop.item), rolls=float(drop.quantity))
    elif drop.kind is DropKind.Coin:
        row.update(quantity=float(drop.quantity))
    elif drop.kind is DropKind.Card:
        row.update(item=str(drop.item), name=source.card_name(str(drop.item)))
    elif drop.kind is DropKind.Talent:
        row.update(name=source.talent_at(drop_rows.talent_index(int(drop.quantity))))
    elif drop.kind is DropKind.Recipe:
        tab = int(str(drop.item).removeprefix("SmithingRecipes") or 0)
        row.update(tab=tab, name=source.recipe_at(tab, int(drop.quantity)))
    else:
        row.update(item=str(drop.item), name=source.item_name(str(drop.item)), quantity=float(drop.quantity))
    gate = _gate(drop, source)
    if gate is not None:
        row["gate"] = gate
    return row


def _drops(drops: list[Drop], source: Source) -> list[dict[str, Any]]:
    return [row for row in (drop_row(one, source) for one in drops) if row is not None]


def _code_drops(rules: EnemyRules | None, source: Source) -> dict[str, list[dict[str, Any]]]:
    """Drops the game's code hands over at a kill, by monster."""
    found: dict[str, list[dict[str, Any]]] = {}
    for one in rules.code_drops if rules else []:
        if one.condition != "none_held":
            continue
        found.setdefault(one.monster, []).append(
            {"kind": str(DropKind.Item), "chance": float(one.chance), "item": one.item,
             "name": source.item_name(one.item), "quantity": float(one.quantity),
             "gate": {"condition": one.condition}}
        )
    return found


#: The Master Classes, as the page names them.
BONES, TEMPEST, ARCANE = "Death Bringer", "Wind Walker", "Arcane Cultist"
#: The class a drop names when every class but the one the game tests gets it.
OTHER_CLASSES = "Other classes"


def class_drops(enemy: Enemy, source: Source) -> list[dict[str, Any]]:
    """What a kill of this monster gives each Master Class, by the game's rules.

    Every roll needs the monster's first drop to be its coins, and the amounts
    are before the player's own bonuses. `ClassDropsFacts` says who each class's
    roll skips; `TempestDropsFacts` holds the Wind Walker's dust, bow, ring and
    medallion rules.
    """
    classes = source.repo(published(CLASS_DROPS)).row()
    tempest = source.repo(EnemyRulesRepository).only(published(TEMPEST_DROPS))
    rules = source.repo(EnemyRulesRepository).only(published(ENEMY_RULES))
    coins = _coins(enemy)
    if classes is None or tempest is None or coins is None:
        return []
    key = str(enemy.internal_name)
    # A crystal's coins are rewritten to a multiple of its spawner's when it
    # appears, so only what does not follow the coins can be said of it.
    crystal = rules is not None and key.startswith(rules.crystal.prefix)
    place = enemy.map_data
    map_id = int(place.map.id) if place is not None else None
    out: list[dict[str, Any]] = []

    def add(kind: str, item: str, chance: float, quantity: float | None, most: int = 1) -> None:
        row: dict[str, Any] = {"class": kind, "item": item, "name": source.item_name(item), "chance": chance}
        if quantity is not None:
            row["quantity"] = quantity
        if most > 1:
            row["most"] = most
        out.append(row)

    def rolls(roll: Any) -> bool:
        return bool(roll.gives(key)) and (roll.excluded_map is None or map_id != roll.excluded_map)

    if crystal:
        add(TEMPEST, classes.novadust_item, float(tempest.novadust_chance), None)
        return out
    bones = classes.bones
    if rolls(bones) and bones.item(coins):
        add(BONES, str(bones.item(coins)), float(bones.chance), bones.quantity(coins), bones.most)
    dust = classes.dust
    if rolls(dust):
        add(TEMPEST, f"{dust.item_prefix}{tempest.dust_type(coins)}", float(dust.chance),
            tempest.dust_quantity(coins), dust.most)
    weapon, ring = tempest.weapon(coins), tempest.ring(coins)
    if weapon is not None:
        add(TEMPEST, f"EquipmentBowsTempest{weapon}", float(tempest.weapon_chance), None)
    if ring is not None:
        add(TEMPEST, f"EquipmentRingsTempest{ring}", float(tempest.ring_chance), None)
    medallions = source.repo(RandoListRepo).as_list
    listed = medallions[classes.medallion_list].elements if classes.medallion_list < len(medallions) else []
    if key in listed and map_id is not None:
        add(TEMPEST, classes.medallion_item, tempest.medallion(map_id), None)
    add(TEMPEST, classes.novadust_item, float(tempest.novadust_chance), None)
    tachyons = classes.tachyons
    if rolls(tachyons) and tachyons.item(coins):
        add(ARCANE, str(tachyons.item(coins)), float(tachyons.chance), tachyons.quantity(coins), tachyons.most)
    out += parchment_drops(key, source)
    return out


def parchment_drops(key: str, source: Source) -> list[dict[str, Any]]:
    """The Parchment monster's drops by the killer's class: the Royal Guardian's
    at its chance (before the Royal Armory's bonuses), every other class's on
    every kill."""
    rule = source.repo(RoyalArmoryRules).only(RoyalParchmentDropsFacts)
    if rule is None or key != rule.monster:
        return []
    royal = next((one for one in source.repo(GameClassRepo).as_list if int(one.index) == rule.royal_class), None)
    if royal is None:
        return []
    return [
        {"class": str(royal.name).replace("_", " ").title(), "item": rule.item, "name": source.item_name(rule.item),
         "chance": float(rule.chance), "quantity": 1},
        {"class": OTHER_CLASSES, "item": rule.other_item, "name": source.item_name(rule.other_item),
         "chance": 1.0, "quantity": rule.other_quantity},
    ]


def _stats(
    attack: float | None, health: float, defence: float | None, exp: float | None, source: Source
) -> dict[str, Any]:
    tempest = source.repo(EnemyRulesRepository).only(published(TEMPEST_DROPS))
    rules = source.repo(EnemyRulesRepository).only(published(ENEMY_RULES))
    return {
        "attack": attack,
        "health": health,
        "defence": defence,
        "exp": exp,
        "accuracy": (
            [defence / float(tempest.accuracy_low_divide), defence * float(tempest.accuracy_high_times)]
            if tempest is not None and defence is not None else None
        ),
        "defence0": (
            rules.damage.defence_for_no_damage(attack) if rules is not None and attack is not None else None
        ),
    }


#: Why a boss monster's row differs from ``MonsterDefinitions``.
BossFacts = dict[str, Any]


def boss_facts(source: Source) -> tuple[dict[str, BossFacts], set[str]]:
    """Each fought boss monster's stats at the fight and the items its kill adds once,
    and the boss monsters no fight uses.

    Empty where the build predates the boss rules.
    """
    rules = source.repo(published(BOSS_RULES)).row()
    if rules is None:
        return {}, set()
    details = source.repo(BossDetailRepo)
    letters = difficulties()
    found: dict[str, BossFacts] = {}
    unfought: set[str] = set()
    for fight in rules.fights:
        if fight.boss >= len(bosses()):
            continue
        prefix = bosses()[fight.boss]
        unfought |= {f"{prefix}{letter}" for letter in letters[fight.difficulties:]}
        for difficulty, letter in enumerate(letters[:fight.difficulties]):
            monster = f"{prefix}{letter}"
            row = details.get(monster)
            if row is None:
                continue
            showdowns = fight.health.kind == "showdowns"
            handled = rules.kill(monster) or next(
                ((one, 0) for one in rules.kills if one.monsters[0].startswith(prefix)), None)
            found[monster] = {
                "health": fight.health.at(float(row.health), difficulty),
                # The Emperor's fight reads Kattlekruk's slot for both: left out.
                "defence": None if showdowns else float(row.defence),
                "exp": None if showdowns else float(row.exp),
                "scaled": "showdowns" if showdowns else None,
                "once": {one.item for one in handled[0].splices} if handled else set(),
            }
    return found, unfought


def _weakness(coins: float | None, source: Source) -> str | None:
    tempest = source.repo(EnemyRulesRepository).only(published(TEMPEST_DROPS))
    rules = source.repo(CompassRules).only(published(WINDWALKER_RULES))
    if coins is None or tempest is None or rules is None or not rules.elements:
        return None
    return str(rules.elements[tempest.weakness(coins) % len(rules.elements)])


def enemy_rows(source: Source) -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    """Every fighting monster's row, and the shared tables' rows by table."""
    rules = source.repo(EnemyRulesRepository).only(published(ENEMY_RULES))
    # Every monster that fights, and every other one that drops anything (skill
    # nodes, colosseum chests): the shared tables' sources are all of them.
    fought = [
        enemy for enemy in source.repo(EnemyRepo).as_list
        if enemy.details is not None and (
            str(enemy.details.afk_type) == FIGHTING or str(enemy.internal_name) in _titles()
            or any(float(one.chance) > 0 for one in (enemy.drops.drops if enemy.drops else []))
        )
    ]
    pages = _pages(source, fought)
    areas = _areas(source)
    spawned = _spawned(source)
    wiki_places = _places()
    cards = {str(card.monster): card for _, card in source.repo(CardRepo).items()}
    by_set = crystals()
    code = _code_drops(rules, source)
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
            else _world_of_crystal(key if key.startswith(rules.crystal.prefix) else crystal_id, rules)
            if rules is not None else None
        )
        # A monster no map fights and the wiki places nowhere: the maps whose scene spawns it.
        if not places and not placed and key in spawned:
            places, world = spawned[key][0], world or spawned[key][1]
        coins = _coins(enemy)
        attack = float(details.damages[0]) if details.damages else 0.0
        scaled = (
            "crystal" if rules and key.startswith(rules.crystal.prefix)
            else "player" if key in player_scaled else None
        )
        boss = fights.get(key)
        stats = (
            _stats(None, boss["health"], boss["defence"], boss["exp"], source) if boss is not None
            else _stats(attack, float(details.monster_hp_total), float(details.defence),
                        float(details.exp_given), source)
        )
        drops = _drops(enemy.drops.drops if enemy.drops else [], source) + code.get(key, [])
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
            **_link(source, key, title[0] if title else None, str(details.afk_type)),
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
            "weakness": _weakness(coins, source),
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
                **_stats(attack * float(rule.damage), row["health"] * float(rule.hp),
                         row["defence"] * float(rule.defence), row["exp"] * float(rule.exp), source),
                "expBonus": rule.exp_bonus,
                "coins": coins * float(rule.coins) if coins is not None else None,
            }
        rows.append(row)
    tables = {
        str(name): _drops(list(table.drops), source)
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
