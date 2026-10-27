"""An enemy's drops: its drop table, its coins, the class drops and the code-held drops."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import drops as drop_rows
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models.enemies.drop import Drop
from idleonwikibot.models.enemies.enemy import Enemy
from idleonwikibot.models.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos.enemies.enemy_rules import EnemyRules as EnemyRulesRepository
from idleonwikibot.repos.enemies.enemy_rules_facts import EnemyRulesFacts
from idleonwikibot.repos.enemies.tempest_drops_facts import TempestDropsFacts
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.talents.classes.class_drops_facts import ClassDropsFacts
from idleonwikibot.repos.talents.family_bonuses.game_class_repo import GameClassRepo
from idleonwikibot.repos.world_6.royal_armory.royal_armory_rules import RoyalArmoryRules
from idleonwikibot.repos.world_6.royal_armory.royal_parchment_drops_facts import (
    RoyalParchmentDropsFacts,
)

#: What the game names a monster's money drop.
COIN = "COIN"


def enemy_coins(enemy: Enemy) -> float | None:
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


def enemy_drops(drops: list[Drop], source: Source) -> list[dict[str, Any]]:
    return [row for row in (drop_row(one, source) for one in drops) if row is not None]


def enemy_code_drops(rules: EnemyRules | None, source: Source) -> dict[str, list[dict[str, Any]]]:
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
    classes = source.repo(ClassDropsFacts).row()
    tempest = source.repo(EnemyRulesRepository).only(TempestDropsFacts)
    rules = source.repo(EnemyRulesRepository).only(EnemyRulesFacts)
    coins = enemy_coins(enemy)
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
