"""``Module:WindWalker/data.json``: the Wind Walker's abominations and Compass upgrades.

- **Abominations** (`CompassTitanRepo`, `CompassUpgradeRepo`, `MapNameRepo`,
  `ItemRepo`, `WindwalkerRulesFacts`): each abomination in the game's order, its
  map, HP and weakness (the game's rules), and the bonus its Abomination Slayer
  upgrade gives, with the dust that upgrade is bought with.
- **Compass** (`CompassUpgradeRepo`, `RandoListRepo`, `ItemRepo`,
  `WindwalkerRulesFacts`): each upgrade with its group, in the group's order (the
  game's `RANDOlist` lists), its dust, the cost of its first level at the least
  dust price (spread by the list its own column 10 names, as the game prices
  it), its growth, its most levels and every level's cost summed
  (``costToMax``, none where the most is unbounded). The Abomination Slayer
  upgrades past the abominations the game has are left out.
- **Drops** (`EnemyRepo`, `ItemRepo`, `TempestDropsFacts`, `WindwalkerRulesFacts`):
  each fighting monster on a world's map, by world, with its map, HP and the
  accuracy it needs (5% and 100% to hit), and what it drops in Tempest Form by
  its coins (the game's rules): its dust and base quantity, weapon, ring and
  weakness, and the medallion chance on its map; with the drop chances every
  monster shares, before the player's own bonuses. A fighting monster on no
  map (a boss, a miniboss) is under ``unplaced``, with no area or medallion.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, geometric, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    fitted_curve,
)
from idleonwikibot.facts.misc.tempest_drops import TEMPEST_DROPS
from idleonwikibot.facts.misc.windwalker_rules import WINDWALKER_RULES
from idleonwikibot.models.misc.compass_upgrade_fill import CompassUpgradeFill
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.enemy.enemy_repo import EnemyRepo
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.compass_titan_repo import CompassTitanRepo
from idleonwikibot.repos.misc.compass_upgrade_fill_repo import CompassUpgradeFillRepo
from idleonwikibot.repos.misc.compass_upgrade_repo import GROUPS, CompassUpgradeRepo
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo
from idleonwikibot.repos.published import published

#: The group of the Abomination Slayer upgrades: its nth is abomination n's.
SLAYERS = "Abomination"

#: Most levels past which an upgrade counts as unbounded (the game writes 999999).
UNBOUNDED = 100000


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def dust_name(items: ItemRepo, kind: int) -> str:
    """The dust an upgrade is bought with, by the game's number (item ``Dust<n>``)."""
    item = items.get(f"Dust{kind}")
    return said(item.display_name) if item is not None else f"Dust{kind}"


def windwalker_data(source: Source, version: str) -> DataPage:
    """The abominations and the Compass."""
    rules = source.repo(published(WINDWALKER_RULES)).row()
    items = source.repo(ItemRepo)
    maps = source.repo(MapNameRepo).as_list
    titans = source.repo(CompassTitanRepo).as_list
    upgrades = source.repo(CompassUpgradeRepo).as_list
    rando = source.repo(RandoListRepo)
    slayers = [one for one in upgrades if one.group == SLAYERS]

    abominations: list[dict[str, Any]] = []
    for index, titan in enumerate(titans):
        slayer = slayers[index] if index < len(slayers) else None
        map_id = int(titan.map_id)
        abominations.append(
            {
                "index": index,
                "name": said(titan.monster),
                "area": said(maps[map_id].name) if map_id < len(maps) else None,
                "hp": rules.hp(index) if rules else None,
                "weakness": rules.weakness(map_id, int(titan.face_x)) if rules else None,
                "bonus": said(slayer.description).split("@")[-1].strip() if slayer else None,
                "value": slayer.bonus_value if slayer else None,
                "dust": dust_name(items, int(slayer.dust_type)) if slayer else None,
            }
        )

    compass: list[dict[str, Any]] = []
    for listing, label in GROUPS:
        try:
            members = [int(one) for one in rando.elements(listing)]
        except KeyError:
            members = []
        for position, at in enumerate(members):
            if label == SLAYERS and position >= len(titans):
                continue
            compass.append(_upgrade(upgrades[at], at, label, rules, items, rando))
    for at, one in enumerate(upgrades):
        if not one.group:
            compass.append(_upgrade(one, at, "", rules, items, rando))
    fills = {int(one.index): one for one in source.repo(CompassUpgradeFillRepo).as_list}
    for row in compass:
        row.update(_compass_fill(fills.get(int(row["index"]))))

    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "abominations": abominations,
        "compass": compass,
        "drops": _drops(source, rules, items),
    }
    return DataPage(
        title="Module:WindWalker/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="WindWalker-data.json",
    )


def compass_cost_formula(rules: Any, first: float, growth: float, surplus: bool) -> str:
    """A Compass upgrade's next level at level ``L``, at the least dust price and
    before the reductions a save gives: the game's ``CompassUpgCost``,
    ``first × growth^L``, plus ``((a·L)² + b·L) × c^L`` on a Path upgrade."""
    formula = geometric(first, growth)
    if surplus:
        formula += (f" + (pow({number(float(rules.surplus_times))} * L, 2) + {number(float(rules.surplus_add))} * L)"
                    f" * pow({number(float(rules.surplus_growth))}, L)")
    return check(formula)


def _upgrade(one: Any, at: int, group: str, rules: Any, items: ItemRepo, rando: RandoListRepo) -> dict[str, Any]:
    most = int(one.max_level)
    # The surplus test reads the column the fact names; the price's list is the
    # one the upgrade's path (column 10) numbers.
    surplus = rules is not None and rules.surplus_word in str(_column(one, rules.surplus_column))
    listed = _listing(rando, (rules.group_list if rules else 0) + int(one.path))
    size, position = len(listed), (listed.index(str(at)) if str(at) in listed else -1)
    cost = (lambda level: rules.cost(one.base_cost, one.cost_scaling, size, position, level, surplus)) if rules else None
    return {
        "index": at,
        "name": said(one.name),
        "group": group,
        "dust": dust_name(items, int(one.dust_type)),
        "cost": cost(0) if cost else None,
        "growth": one.cost_scaling,
        "maxLevel": most,
        "costToMax": sum(cost(level) for level in range(most)) if cost and most < UNBOUNDED else None,
        # The surplus term is 0 at level 0: the first level's cost is the factor.
        "costFormula": compass_cost_formula(rules, cost(0), float(one.cost_scaling), surplus) if cost else None,
        "value": one.bonus_value,
        "text": said(one.description),
    }


def _compass_fill(fill: CompassUpgradeFill | None) -> dict[str, Any]:
    """An upgrade's marks as its row publishes them.

    ``curve`` is what ``{`` stands for (and ``}``, one plus it in hundredths);
    ``dollarCurve`` what ``$`` stands for where the screen computes it from the
    upgrade's level, ``dollarReadsSave`` where it reads the player.
    """
    if fill is None:
        return {}
    out: dict[str, Any] = {}
    drawn = fitted_curve(fill.bonus)
    if drawn is not None:
        out["curve"] = drawn
    if fill.dollar is not None and (dollar := fitted_curve(fill.dollar)) is not None:
        out["dollarCurve"] = dollar
    elif fill.dollar_reads_save:
        out["dollarReadsSave"] = True
    return out


def _listing(rando: RandoListRepo, number: int) -> list[str]:
    """`RANDOlist` entry ``number``'s elements, as the game reads them by position."""
    rows = rando.as_list
    return [str(one) for one in rows[number].elements] if number < len(rows) else []


def _item(items: ItemRepo, key: str) -> dict[str, str]:
    item = items.get(key)
    return {"id": key, "name": said(item.display_name) if item is not None else key}


def _drops(source: Source, rules: Any, items: ItemRepo) -> dict[str, Any] | None:
    """Each fighting monster's Tempest drops, by world, in the game's order."""
    tempest = source.repo(published(TEMPEST_DROPS)).row()
    if tempest is None or rules is None:
        return None
    worlds: dict[str, list[dict[str, Any]]] = {}
    unplaced: list[dict[str, Any]] = []
    for enemy in source.repo(EnemyRepo).as_list:
        place, details, table = enemy.map_data, enemy.details, enemy.drops
        if details is None or table is None or not table.drops or details.afk_type != "FIGHTING":
            continue
        first = table.drops[0]
        if first.item != "COIN":
            continue
        coins = float(first.quantity)
        weapon, ring = tempest.weapon(coins), tempest.ring(coins)
        (worlds.setdefault(str(place.world), []) if place is not None else unplaced).append(
            {
                "id": enemy.internal_name,
                "name": said(enemy.display_name or details.name),
                "area": said(place.map.name) if place is not None else None,
                "hp": details.monster_hp_total,
                "accuracy": [details.defence / tempest.accuracy_low_divide,
                             details.defence * tempest.accuracy_high_times],
                "coins": coins,
                "dust": {**_item(items, f"Dust{tempest.dust_type(coins)}"), "quantity": tempest.dust_quantity(coins)},
                "weapon": _item(items, f"EquipmentBowsTempest{weapon}") if weapon is not None else None,
                "ring": _item(items, f"EquipmentRingsTempest{ring}") if ring is not None else None,
                "weakness": rules.elements[tempest.weakness(coins) % len(rules.elements)],
                "medallion": tempest.medallion(int(place.map.id)) if place is not None else None,
            }
        )
    return {
        "chances": {"weapon": tempest.weapon_chance, "ring": tempest.ring_chance, "stone": tempest.stone_chance,
                    "novadust": tempest.novadust_chance},
        "worlds": [{"world": world, "monsters": monsters} for world, monsters in worlds.items()],
        "unplaced": unplaced,
    }


def _column(row: Any, number: int) -> Any:
    """The value of a model's column ``number``, whatever the model names it."""
    for name, at in type(row).columns.items():
        if at == number:
            return getattr(row, name)
    return None
