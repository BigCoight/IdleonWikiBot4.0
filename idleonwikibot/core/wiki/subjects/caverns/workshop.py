"""The Caverns' shops: Kaipu's schematics, Cosmo's majiks, the Fountain's upgrades.

Every price here is paid in one of the Hole's resources, ``Holes[9][i]``. The
index is published and ``Module:Caverns`` names it: the game draws each as a
glyph of an icon font (``HolesInfo[29][0].charAt(i)``) and never names them.
0-9 are the Well's sediments, 10-19 the harp notes, 20-29 the rupies, and 30
onwards the Fountain's currencies (``CanWeAfford_FountainUPG`` pays from
``Holes[9][30 + column 3]``).

Discounts that read a save are left out: the Lamp's schematic discount
(``0.85 ** Holes[21][5]``) and the Fountain's measurement reduction.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.caverns.holes_info import (
    ENHANCE_MAX,
    holes_info,
    number,
    said,
)
from idleonwikibot.models.world5.hole.cosmo_upgrade import CosmoUpgrade
from idleonwikibot.models.world5.hole.fountain_upgrade import FountainUpgrade
from idleonwikibot.repos.world5.hole.cosmo_upgrade_repo import CosmoUpgradeRepo
from idleonwikibot.repos.world5.hole.fountain_upgrade_repo import FountainUpgradeRepo

#: `HolesBuildings` columns: name, the resource paid in, the flat price, the
#: flag that the flat price applies, and the description.
NAME, PAID_IN, PRICE, FLAT, DESCRIPTION = 0, 2, 3, 4, 5
#: The rows of `HolesBuildings` in the order Kaipu lists them (``BuildCost``).
SCHEMATIC_ORDER = 40

#: The most schematics the game ever offers (``SchematicsAvailable``).
MOST_SCHEMATICS = 105

#: Where the Fountain's currencies start among the Hole's resources.
FOUNTAIN_CURRENCIES = 30

#: How many of each group's majiks the game has made (``CosmoUpgCoded``): the
#: rest are "Confused Bonus" rows that do nothing.
MAJIKS_MADE = (5, 7, 7)

#: The majik whose bonus compounds rather than adds: ``CosmoBonusQTY(2, 1)`` is
#: ``3 ** level``, where every other is its column 0 times the level.
COMPOUNDING = {(2, 1): 3}

#: The name the game gives a majik it has not made.
UNMADE_MAJIK = "Confused_Bonus"


def schematics_offered(level: int) -> int:
    """``SchematicsAvailable``: how many schematics Kaipu offers at ``level``."""
    return min(MOST_SCHEMATICS, round(1 + 3 * level + level // 5))


def unlock_level(position: int) -> int | None:
    """The Kaipu level at which the schematic at ``position`` is offered.

    A villager starts at level 1, so nothing is offered earlier.
    """
    if position >= MOST_SCHEMATICS:
        return None
    level = 1
    while schematics_offered(level) <= position:
        level += 1
    return level


def build_cost(position: int, row: list[str]) -> float:
    """``BuildCost(t)`` for the schematic at display position ``t``, before discounts.

    ``row`` is the `HolesBuildings` row shown there: column 4 ``"1"`` means the
    price is column 3 as written; otherwise column 2 picks one of three curves.
    """
    if str(row[FLAT]) == "1":
        return float(row[PRICE])
    tier = float(row[PAID_IN])
    t = position
    if tier < 10:
        return float(50 * 1.28 ** (t + math.floor(t / 2.7)))
    if tier < 20:
        u = t - 16
        return float(50 * 1.28 ** (u + math.floor(u / 2.7)) * 1.23 ** min(max(0, u / 2), 14))
    u = t - 54
    return float(40 * 1.34 ** (u + math.floor(u / 2.7)) * 1.26 ** min(max(0, u / 2), 14))


def schematic_rows(source: Source) -> list[dict[str, Any]]:
    """Every schematic Kaipu can offer, in the order his screen lists them.

    ``position`` is the place in that order (``HolesInfo[40]``) and names the
    picture (``Schematic<position>``); ``level`` is the Kaipu level that offers
    it, None for a schematic past the most he offers. ``currency`` indexes the
    Hole's resources (column 2 of the building).

    Read from the sections rather than `HoleBuildingRepo`: the order is a list
    of rows by position (``BuildCost`` reads ``HolesInfo[40][t]`` as the row at
    ``t``), so the repository's ``display_order``, which pairs each row with
    ``HolesInfo[40][row]``, is not the row's position.
    """
    buildings = source.version.section("HolesBuildings")
    order = holes_info(source)[SCHEMATIC_ORDER]
    rows = []
    for position, at in enumerate(order):
        row = buildings[int(at)]
        rows.append({
            "position": position,
            "name": said(row[NAME]),
            "level": unlock_level(position),
            "cost": round(build_cost(position, row)),
            "currency": int(float(row[PAID_IN])),
            "description": said(row[DESCRIPTION]),
        })
    return rows


def majik_rows(source: Source) -> list[list[dict[str, Any]]]:
    """Cosmo's three groups of majiks: Hole, Village, Idleon.

    ``maxLevel`` is one conjured level and ``EnhanceMaxLV`` enhanced ones.
    ``compounds`` is set where a level multiplies the bonus by that much.
    """
    caps = holes_info(source)
    groups: list[list[dict[str, Any]]] = [[] for _ in MAJIKS_MADE]
    for upgrade in source.repo(CosmoUpgradeRepo).as_list:
        assert isinstance(upgrade, CosmoUpgrade)
        group, index = int(upgrade.group), int(upgrade.index)
        if index >= MAJIKS_MADE[group] or said(upgrade.name) == said(UNMADE_MAJIK):
            continue
        row: dict[str, Any] = {
            "name": said(upgrade.name),
            "perLevel": number(upgrade.bonus_per_level),
            "maxLevel": 1 + int(caps[ENHANCE_MAX + group][index]),
            "description": said(upgrade.description),
        }
        if (group, index) in COMPOUNDING:
            row["compounds"] = COMPOUNDING[(group, index)]
        groups[group].append(row)
    return groups


def fountain_rows(source: Source) -> list[list[dict[str, Any]]]:
    """The Fountain's three waters' upgrades, each in the order they unlock.

    An upgrade unlocks when the one named by column 1 reaches level 10; the
    first of each water has none. Listed by that upgrade, then by position.
    """
    groups: list[list[FountainUpgrade]] = [[], [], []]
    for upgrade in source.repo(FountainUpgradeRepo).as_list:
        assert isinstance(upgrade, FountainUpgrade)
        groups[int(upgrade.group)].append(upgrade)
    return [
        [
            {
                "name": said(one.name),
                "currency": FOUNTAIN_CURRENCIES + int(one.currency),
                "baseCost": number(one.base_cost),
                "costScaling": number(one.cost_multiplier),
                "perLevel": number(one.bonus_per_level),
                "description": said(one.description),
            }
            for one in sorted(group, key=lambda u: (int(u.unlocked_by), int(u.index)))
        ]
        for group in groups
    ]
