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

The abominations and each Compass tab are declared tables; an article's
``group=`` chooses the tab. ``Module:WindWalker`` keeps the drops tiles and the
medallion line, which are not table rows, and reads the keys published beside
the declared tables.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.effect_notes import fill_note
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world_6.compass.compass_cost_rule import COMPASS_COST
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_6.compass.compass_upgrade_fill import CompassUpgradeFill
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.overrides.constants.world_6.compass import UNBOUNDED
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos.enemies.tempest_drops_facts import TempestDropsFacts
from idleonwikibot.repos.enemies.tempest_gear_repo import TempestGearRepo
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.world_6.compass.compass_rules import CompassRules
from idleonwikibot.repos.world_6.compass.compass_titan_repo import CompassTitanRepo
from idleonwikibot.repos.world_6.compass.compass_upgrade import CompassUpgrade
from idleonwikibot.repos.world_6.compass.compass_upgrade_fill_repo import (
    CompassUpgradeFillRepo,
)
from idleonwikibot.repos.world_6.compass.compass_upgrade_repo import GROUPS
from idleonwikibot.repos.world_6.compass.windwalker_rules_facts import (
    WindwalkerRulesFacts,
)
from idleonwikibot.subjects.world_6.compass.tempest_gear import TempestGearRow

#: The group of the Abomination Slayer upgrades: its nth is abomination n's.
SLAYERS = "Abomination"

#: Most levels past which an upgrade counts as unbounded (the game writes 999999).


def dust_name(items: ItemRepo, kind: int) -> str:
    """The dust an upgrade is bought with, by the game's number (item ``Dust<n>``)."""
    item = items.get(f"Dust{kind}")
    return spaced(item.display_name) if item is not None else f"Dust{kind}"


def _lists(source: Source, _version: str = "") -> dict[str, Any]:
    """The abominations, the Compass and the Tempest drops, as the module reads them.

    It prices every upgrade, so a page works it out once (``built_by``)."""
    rules = source.repo(CompassRules).only(WindwalkerRulesFacts)
    items = source.repo(ItemRepo)
    maps = source.repo(MapNameRepo).as_list
    titans = source.repo(CompassTitanRepo).as_list
    upgrades = source.repo(CompassUpgrade).as_list
    rando = source.repo(RandoListRepo)
    slayers = [one for one in upgrades if one.group == SLAYERS]
    lists = {number: _listing(rando, number) for number in range(len(rando.as_list))}

    abominations: list[dict[str, Json]] = []
    for index, titan in enumerate(titans):
        slayer = slayers[index] if index < len(slayers) else None
        map_id = int(titan.map_id)
        abominations.append(
            {
                "index": index,
                "name": spaced(titan.monster),
                "area": spaced(maps[map_id].name) if map_id < len(maps) else None,
                "hp": rules.hp(index) if rules else None,
                "weakness": rules.weakness(map_id, int(titan.face_x)) if rules else None,
                "bonus": spaced(slayer.description).split("@")[-1].strip() if slayer else None,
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
            compass.append(_upgrade(source, upgrades[at], at, label, items, lists))
    for at, one in enumerate(upgrades):
        if not one.group:
            compass.append(_upgrade(source, one, at, "", items, lists))
    upgraded = source.repo(CompassUpgrade)
    for row in compass:
        row.update(_compass_fill(upgraded.part(upgraded.at(int(row["index"])), CompassUpgradeFillRepo)))
    return {"abominations": abominations, "compass": compass, "drops": _drops(source, rules, items)}


#: Each Compass tab's caption, by the game's group. The upgrades in no group
#: are Misc, except each "<group> Path", which opens its group's tab.
CAPTIONS = {"Misc": "Misc.", "Elemental": "Elemental Path", "Fighter": "Fighter Path",
            "Survival": "Survival Path", "Nomadic": "Nomadic Path", "Abomination": "Abominations"}

#: The upgrades the game draws with their own picture: editors have uploaded
#: every one (the pictures are embargoed, IdleOn:Embargoes/Wind Walker). One
#: past them, drawn with a shared picture, is drawn where the wiki has its file;
#: the wiki has none for the Abomination Slayer upgrades.
OWN_PICTURES = bot_parameter(106, why="a bound, step or probe of the bot's own search, not a value of the game")


def _compass_picture(row: dict[str, Any]) -> str | None:
    return None if row["group"] == SLAYERS else f"Compass {row['name']}.png"

#: A sentence of an upgrade's text that only reports the player's state, where
#: its `$` reads the save.
SAVE_SENTENCES = (re.compile(r"\s*Your current [^.!@]*?is \$[.!]?"), re.compile(r"[^@]*?is giving you \$ DMG!"))


def tab_of(one: dict[str, Any]) -> str:
    """An upgrade's Compass tab: its group, its Path's group, or Misc."""
    if one["group"]:
        return str(one["group"])
    path = re.match(r"^([A-Za-z]+) Path$", one["name"])
    return path.group(1) if path and path.group(1) in CAPTIONS else "Misc"


class WindWalker(Subject):
    """The Wind Walker's abominations and Compass upgrades."""

    place = Place("Compass")

    notes = "Data:Wind Walker Notes"

    built_by = _lists

    abominations = Table[Mapping[str, Json]](
        "abomination_rows",
        key="name",
        files={"weakness_file": "Weakness {weakness}.png", "dust_file": lambda row: f"{row['dust']}.png" if row["dust"] else None},
    )
    # One tab of upgrades: group= chooses it, a group's Path upgrade first. A
    # typed level prices each level by the bot's formula, at the least dust
    # price, before the reductions a save gives; a one-level purchase keeps its price.
    compass = Table(
        "compass_rows",
        key="name",
        caps=(CompassUpgrade, "name"),
        filters=("group",),
        files={"picture_file": _compass_picture, "shared_picture_file": _compass_picture, "cost_file": lambda row: f"{row['dust']}.png" if row["dust"] else None},
        optional_pictures=("shared_picture_file",),
    )
    drops = Table("_no_rows", key="key", notes=False, values="drop_values")
    # Each Tempest weapon and ring: its stats' least and most as it drops over the maps its monsters
    # stand on, and with every upgrade slot filled with the stone that adds most.
    tempestGear = Table(TempestGearRepo, key="name", row=TempestGearRow, notes=False)  # noqa: N815 - the module's name for the table

    def abomination_rows(self) -> list[dict[str, Any]]:
        return [one | {"value": one["value"] or 0} for one in dict[str, Any](self._built)["abominations"]]

    def compass_rows(self) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        upgrades = dict[str, Any](self._built)["compass"]
        for tab in CAPTIONS:
            rows: list[dict[str, Json]] = []
            opening: list[dict[str, Json]] = []
            for one in upgrades:
                if tab_of(one) != tab:
                    continue
                text = one["text"]
                if one.get("dollarReadsSave"):
                    for sentence in SAVE_SENTENCES:
                        text = sentence.sub("", text)
                top: Json = one["maxLevel"] if one["costToMax"] is not None else None
                curve = one.get("curve")
                row: dict[str, Json] = {
                    "name": one["name"], "group": tab, "tab_caption": CAPTIONS[tab], "text": text,
                    "picture_check": "yes" if one["index"] >= OWN_PICTURES else "no",
                    "curve": curve or {"kind": "add", "per": one["value"]},
                    "multi_curve": curve, "dollar_curve": one.get("dollarCurve"), "dollar_note": one.get("dollarNote"),
                    "dust": one["dust"], "cost": one["cost"], "growth": one["growth"], "cost_to_max": one["costToMax"],
                    "cost_formula": one["costFormula"] if one["maxLevel"] != 1 else None,
                    "level_max": top,
                    "max_shown": top,
                }
                # A group's Path upgrade opens its tab.
                (opening if one["group"] == "" and tab != "Misc" else rows).append(row)
            out += opening + rows
        return out

    def _no_rows(self) -> list[dict[str, Json]]:
        return []

    def drop_values(self) -> dict[str, Any]:
        """The Tempest drops, which `Module:WindWalker` draws as tiles."""
        return dict(dict[str, Any](self._built)["drops"])


#: ``CompassUpgCost``, read with an upgrade's level as ``L``.
COMPASS = CostRead(COMPASS_COST, "CompassUpgCost", "Compass[0][t]")

#: What ``CompassUpgCost`` reads besides the upgrade, at none: every Compass
#: bonus, the masterclass reductions, and the server's dust price under the
#: rule's own floor, so the price is at the least dust price.
NO_REDUCTIONS: dict[str, object] = {
    "Windwalker(...)": lambda *_: 0,
    'Summoning("First3MC_CostRedux",0,0)': 1,
    'Summoning("AllMasterclassCostRedux",0,0)': 1,
    "server.DustCost": 0,
}

#: The columns of an upgrade's row the rule reads: its base cost, growth and path.
COMPASS_COLUMNS = section_column((1, 2, 10))


def compass_cost(source: Source, at: int, one: Any, lists: dict[int, list[str]], most: int | None) -> RuleCost:
    """Upgrade ``at``'s price by level, at the least dust price and before the
    reductions a save gives: the game's ``CompassUpgCost``, its Path surplus included."""
    row = {number: _column(one, number) for number in COMPASS_COLUMNS}
    lists_h = {"h": {"CompassUpg": {at: row}, "RANDOlist": lists}}
    return COMPASS.price(source, [at, 0], {**NO_REDUCTIONS, "CustomLists": lists_h}, most)


def _upgrade(source: Source, one: Any, at: int, group: str, items: ItemRepo,
             lists: dict[int, list[str]]) -> dict[str, Any]:
    most = int(one.max_level)
    cost = compass_cost(source, at, one, lists, most if most < UNBOUNDED else None)
    return {
        "index": at,
        "name": spaced(one.name),
        "group": group,
        "dust": dust_name(items, int(one.dust_type)),
        "cost": cost.at(0),
        "growth": one.cost_scaling,
        "maxLevel": most,
        "costToMax": cost.total(0, most) if most < UNBOUNDED else None,
        "costFormula": cost.formula,
        "value": one.bonus_value,
        "text": spaced(one.description),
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
    note = fill_note(fill.shows)
    return {**out, "dollarNote": note} if note else out


def _listing(rando: RandoListRepo, number: int) -> list[str]:
    """`RANDOlist` entry ``number``'s elements, as the game reads them by position."""
    rows = rando.as_list
    return [str(one) for one in rows[number].elements] if number < len(rows) else []


def _item(items: ItemRepo, key: str) -> dict[str, str]:
    item = items.get(key)
    return {"id": key, "name": spaced(item.display_name) if item is not None else key}


def _drops(source: Source, rules: Any, items: ItemRepo) -> dict[str, Any] | None:
    """Each fighting monster's Tempest drops, by world, in the game's order."""
    tempest = source.repo(EnemyRules).only(TempestDropsFacts)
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
                "name": spaced(enemy.display_name or details.name),
                "area": spaced(place.map.name) if place is not None else None,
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
