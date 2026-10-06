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
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import check, geometric, number
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.part import Part
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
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


def _lists(source: Source) -> dict[str, Any]:
    """The abominations, the Compass and the Tempest drops, as the module reads them."""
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
    return {"abominations": abominations, "compass": compass, "drops": _drops(source, rules, items)}


#: Each Compass tab's caption, by the game's group. The upgrades in no group
#: are Misc, except each "<group> Path", which opens its group's tab.
CAPTIONS = {"Misc": "Misc.", "Elemental": "Elemental Path", "Fighter": "Fighter Path",
            "Survival": "Survival Path", "Nomadic": "Nomadic Path", "Abomination": "Abominations"}

#: The upgrades the game draws with their own picture: editors have uploaded
#: every one (the pictures are embargoed, IdleOn:Embargoes/Wind Walker). One
#: past them, drawn with a shared picture, is drawn where the wiki has its file;
#: the wiki has none for the Abomination Slayer upgrades.
OWN_PICTURES = 106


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


def _dust(head: str | None = None, **kw: Any) -> Part:
    """A dust as the wiki shows it: its picture and name."""
    return col.picture(head, file=lambda row: f"{row['dust']}.png" if row["dust"] else None, size=27, name="dust",
                       **kw)


class WindWalker(Subject):
    """The Wind Walker's abominations and Compass upgrades."""

    notes = "Data:Wind Walker Notes"

    abominations = Table(
        "abomination_rows", key="name", caption="Abominations", collapsible=True,
        columns=[
            col.area("Area", "area"),
            col.plain("Name", "name"),
            col.amount("HP", "hp"),
            col.picture("Weakness", file="Weakness {weakness}.png", name="weakness", id="weakness"),
            col.text("Upgrade", "bonus", id="bonus", fill={"{": col.number(field="value", format="%.10g")}),
            _dust("Upgrade cost", id="dust"),
        ],
    )
    # One tab of upgrades: group= chooses it, a group's Path upgrade first. A
    # typed level prices each level by the bot's formula, at the least dust
    # price, before the reductions a save gives; a one-level purchase keeps its price.
    compass = Table(
        "compass_rows", key="name", caption="{tab_caption}", filters=("group",), max_level="level_max",
        class_name="wikitable sortable mw-collapsible mw-collapsed",
        columns=[
            col.choose("Name", by=Field("picture_check"), id="name", kinds={
                "no": col.picture(file=_compass_picture, after="<br>", id="picture"),
                "yes": col.picture(file=_compass_picture, after="<br>", if_exists=True, id="shared_picture"),
            }, then=[col.plain(field="name")]),
            col.text("Description", "text", without_totals=True, fill={
                "{": col.per_level(field="curve"), "}": col.per_level(field="multi_curve", form="multi"),
                "$": col.per_level(field="dollar_curve")}),
            _dust("Cost", id="cost", then=[col.costs(
                formula="cost_formula", max="level_max", note="At the least dust price, before reductions.",
                today=col.amount(field="cost", before="<br>'''Base Cost: '''", then=[
                    col.number(field="growth", format="%.10g", before="<br>'''Increment: '''",
                               after="&times;<br>'''Total Cost: '''"),
                    col.amount(field="cost_to_max", empty="&mdash;")]))]),
            col.amount("Max Lv.", "max_shown", id="max"),
        ],
    )

    def abomination_rows(self) -> list[dict[str, Any]]:
        return [one | {"value": one["value"] or 0} for one in _lists(self.source)["abominations"]]

    def compass_rows(self) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        upgrades = _lists(self.source)["compass"]
        for tab in CAPTIONS:
            rows: list[dict[str, Any]] = []
            opening: list[dict[str, Any]] = []
            for one in upgrades:
                if tab_of(one) != tab:
                    continue
                text = one["text"]
                if one.get("dollarReadsSave"):
                    for sentence in SAVE_SENTENCES:
                        text = sentence.sub("", text)
                bounded = one["costToMax"] is not None
                curve = one.get("curve")
                row = {
                    "name": one["name"], "group": tab, "tab_caption": CAPTIONS[tab], "text": text,
                    "picture_check": "yes" if one["index"] >= OWN_PICTURES else "no",
                    "curve": curve or {"kind": "add", "per": one["value"]},
                    "multi_curve": curve, "dollar_curve": one.get("dollarCurve"),
                    "dust": one["dust"], "cost": one["cost"], "growth": one["growth"], "cost_to_max": one["costToMax"],
                    "cost_formula": one["costFormula"] if one["maxLevel"] != 1 else None,
                    "level_max": one["maxLevel"] if bounded else None,
                    "max_shown": one["maxLevel"] if bounded else None,
                }
                # A group's Path upgrade opens its tab.
                (opening if one["group"] == "" and tab != "Misc" else rows).append(row)
            out += opening + rows
        return out

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:WindWalker`` reads: the drops and medallion it keeps
        drawing, and the tables until they are drawn from ``_tables``."""
        return _lists(self.source)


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
