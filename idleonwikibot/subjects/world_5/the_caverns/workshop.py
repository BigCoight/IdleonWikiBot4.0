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

from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.effect_notes import fill_note
from idleonwikibot.core.wiki.numbers import whole_or_float
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules import (
    CAVERNS_SHOP_COSTS,
)
from idleonwikibot.models._core.types import shipped, spaced
from idleonwikibot.models.world_5.the_caverns.building import HoleBuilding
from idleonwikibot.models.world_5.the_caverns.cosmo_upgrades.cosmo_upgrade import (
    CosmoUpgrade,
)
from idleonwikibot.models.world_5.the_caverns.fountain.fountain_upgrade import (
    FountainUpgrade,
)
from idleonwikibot.overrides.constants import bot_parameter, pending
from idleonwikibot.repos.world_5.the_caverns.cosmo_upgrades.cosmo_upgrade_repo import (
    CosmoUpgradeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.cove.cove_upgrade_repo import CoveUpgradeRepo
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_fill_repo import (
    FountainUpgradeFillRepo,
    upgrade_key,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo import (
    FountainUpgradeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.hole_building_repo import HoleBuildingRepo

#: The most schematics the game ever offers (``SchematicsAvailable``).
MOST_SCHEMATICS = bot_parameter(105, why="a bound, step or probe of the bot's own search, not a value of the game")

#: Where the Fountain's currencies start among the Hole's resources.
FOUNTAIN_CURRENCIES = pending(30)

#: How many of each group's majiks the game has made (``CosmoUpgCoded``): the
#: rest are "Confused Bonus" rows that do nothing.
MAJIKS_MADE = pending((5, 7, 7))

#: The majik whose bonus compounds rather than adds, as its repository row holds it.
COMPOUNDING = CosmoUpgrade.COMPOUNDING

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


def build_cost(position: int, building: HoleBuilding) -> float:
    """``BuildCost(t)`` for the schematic at display position ``t``, before discounts.

    ``building`` is the schematic shown there: where its flat cost applies the
    price is that cost as written; otherwise the resource it is paid in picks
    one of three curves.
    """
    if building.flat_cost_applies:
        return float(building.flat_cost)
    tier = float(building.cost_resource)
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
    Hole's resources. A building with no position is not offered.
    """
    offered = [
        one for one in source.repo(HoleBuildingRepo).as_list if one.position is not None
    ]
    rows = []
    for one in sorted(offered, key=lambda one: one.position or 0):
        position = one.position or 0
        rows.append({
            "position": position,
            "name": spaced(shipped(one.name)),
            "level": unlock_level(position),
            "cost": round(build_cost(position, one)),
            "currency": one.cost_resource,
            "description": spaced(shipped(one.description)),
        })
    return rows


def majik_rows(source: Source) -> list[list[dict[str, Any]]]:
    """Cosmo's three groups of majiks: Hole, Village, Idleon.

    ``maxLevel`` is one conjured level and ``EnhanceMaxLV`` enhanced ones.
    ``compounds`` is set where a level multiplies the bonus by that much.
    """
    groups: list[list[dict[str, Any]]] = [[] for _ in MAJIKS_MADE]
    for upgrade in source.repo(CosmoUpgradeRepo).as_list:
        assert isinstance(upgrade, CosmoUpgrade)
        group, index = int(upgrade.group), int(upgrade.index)
        if index >= MAJIKS_MADE[group] or str(upgrade.name) == spaced(UNMADE_MAJIK):
            continue
        row: dict[str, Any] = {
            "name": str(upgrade.name),
            "perLevel": whole_or_float(upgrade.bonus_per_level),
            "maxLevel": (
                None if upgrade.enhance_max_level is None else 1 + upgrade.enhance_max_level
            ),
            "description": str(upgrade.description),
        }
        if (group, index) in COMPOUNDING:
            row["compounds"] = COMPOUNDING[(group, index)]
        groups[group].append(row)
    return groups


def fountain_rows(source: Source) -> list[list[dict[str, Any]]]:
    """The Fountain's three waters' upgrades, each in the order they unlock.

    An upgrade unlocks when the one named by column 1 reaches level 10; the
    first of each water has none. Listed by that upgrade, then by position.
    ``index`` is the position, which names the upgrade's picture
    (``HoleFountainUpg<water>_<index>``). ``dollarCurve`` is what the text's
    ``$`` stands for where the screen computes it from the upgrade's own
    level (`FountainUpgradeFillRepo`).
    """
    fills = {upgrade_key(one): one for one in source.repo(FountainUpgradeFillRepo).as_list}
    groups: list[list[FountainUpgrade]] = [[], [], []]
    for upgrade in source.repo(FountainUpgradeRepo).as_list:
        assert isinstance(upgrade, FountainUpgrade)
        groups[int(upgrade.group)].append(upgrade)
    return [
        [
            {
                "index": int(one.index),
                "name": str(one.name),
                "currency": FOUNTAIN_CURRENCIES + int(one.currency),
                "baseCost": whole_or_float(one.base_cost),
                "costScaling": whole_or_float(one.cost_multiplier),
                "costFormula": fountain_cost_formula(source, int(one.group), int(one.index), float(one.base_cost),
                                                     float(one.cost_multiplier)),
                "perLevel": whole_or_float(one.bonus_per_level),
                "description": str(one.description),
                **_fountain_dollar(fills.get((int(one.group), int(one.index)))),
            }
            for one in sorted(group, key=lambda u: (int(u.unlocked_by), int(u.index)))
        ]
        for group in groups
    ]


#: The Fountain's ``Cost_FountainUPG`` and the Cove's ``Cglunko_upgCost``, each
#: read with an upgrade's level as ``L``.
FOUNTAIN_COST = CostRead(CAVERNS_SHOP_COSTS, "Cost_FountainUPG", "Holes[31][t][i]")
COVE_COST = CostRead(CAVERNS_SHOP_COSTS, "Cglunko_upgCost", "OptionsListAccount[Math.round(630+t)]")

#: The Cove's discounts, at none: its own bonus and Bolaia's study.
NO_COVE_DISCOUNTS: dict[str, object] = {
    'Holes2("Cglunko_upgBon",7,0)': 0,
    'Holes("StudyBolaiaBonuses",17,0)': 0,
    "OptionsListAccount[604]": 0,
}


def fountain_cost_formula(source: Source, water: int, index: int, base: float, growth: float) -> str:
    """A Fountain upgrade's next level at level ``L``: the game's ``Cost_FountainUPG``."""
    lists = {"h": {"HoleFountUPG": {water: {index: {4: base, 5: growth}}}}}
    return FOUNTAIN_COST.price(source, [water, index], {"CustomLists": lists}).formula


def cove_cost(source: Source, upgrade: int, base: float) -> RuleCost:
    """A Cove upgrade's price by level, before the discounts a save gives: the game's ``Cglunko_upgCost``."""
    lists = {"h": {"RandoListo2": {14: {upgrade: base}}}}
    return COVE_COST.price(source, [upgrade, 0], {**NO_COVE_DISCOUNTS, "CustomLists": lists})


def _fountain_dollar(fill: Any) -> dict[str, Any]:
    """A Fountain upgrade's ``$`` as its row publishes it, or nothing."""
    drawn = fitted_curve(fill.curve) if fill is not None else None
    note = fill_note(fill.shows) if fill is not None else None
    return {"dollarCurve": drawn} if drawn is not None else {"dollarNote": note} if note else {}


#: Upgrades on each of the Cove's two pages, Crystal then Jeweled.
COVE_PAGE = pending(12)
#: The name the game gives a Cove upgrade it has not made.
UNMADE_COVE = "IDK_Broh"


def cove_rows(source: Source) -> list[dict[str, Any]]:
    """The Cove's upgrades, Crystal (page 0) then Jeweled (page 1).

    ``Cglunko_upgCost(t)`` is ``base ** level + level``, five times that for an
    odd ``t``, floored below a million; discounts that read a save are left
    out. ``dollarCurve`` is the text's ``$``: the screen writes every upgrade's
    bonus there as the cut it makes to a price, ``floor(1e4 * (1 - 1 / (1 +
    bonus / 100))) / 100``, the game's discount. Upgrade ``i`` of page ``p`` is
    paid in shape ``floor(i / 2) + 6p``, the
    item ``HoleGshape<shape>`` (the screen reads ``OptionsListAccount[654 +
    floor(i / 2) + 6p]``); ``shape`` is that item's name.
    """
    rows = []
    for one in source.repo(CoveUpgradeRepo).as_list:
        if shipped(one.name) == UNMADE_COVE:
            continue
        at, page = one.index, one.page
        i = at % COVE_PAGE
        cost = cove_cost(source, at, float(one.cost_base))
        rows.append({
            "upgrade": at,
            "page": page,
            "name": spaced(shipped(one.name)),
            "description": spaced(shipped(one.description)),
            "perLevel": whole_or_float(one.bonus_per_level),
            "dollarCurve": fitted_curve(one.dollar_curve),
            "costBase": whole_or_float(one.cost_base),
            # The first level's price: the rule's multiple of `base^L + L`, which is 1 at level 0.
            "costTimes": round(cost.at(0)),
            "costFormula": cost.formula,
            "shape": source.item_name(f"HoleGshape{i // 2 + 6 * page}"),
        })
    return rows
