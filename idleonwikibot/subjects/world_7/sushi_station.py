"""``Module:SushiStation/data.json``: the sushi and the station's upgrades."""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from idleonwikibot.core.wiki.curves import curve, fitted_curve, whole
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.effect_notes import noted
from idleonwikibot.core.wiki.numbers import price
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.upgrade_caps import cap_fields
from idleonwikibot.core.wiki.words import name_key
from idleonwikibot.facts.world_7.sushi_station.sushi_cost_rule import SUSHI_COST
from idleonwikibot.models.world_7.sushi_station.sushi_upgrade_fills import (
    SushiUpgradeFill,
)
from idleonwikibot.overrides.constants.world_7.sushi_station import SUSHI_NO_LIMIT
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.sushi_station.sushi import Sushi
from idleonwikibot.repos.world_7.sushi_station.sushi_knowledge_bonus_repo import (
    SushiKnowledgeBonusRepo,
)
from idleonwikibot.repos.world_7.sushi_station.sushi_station_upgrade_repo import (
    SushiStationUpgradeRepo,
)
from idleonwikibot.repos.world_7.sushi_station.sushi_upgrade_fills_repo import (
    SushiUpgradeFillsRepo,
)
from idleonwikibot.views.upgrade_caps import row_tops, upgrade_caps

#: What the sushi station's upgrade table writes as a max level to mean none:
#: `CanWeBuyUpg` lets any level through where the max is above this.

#: The branch answering a station upgrade's amount.
SUSHI = ("SushiStuff", "UpgradeQTY")


def _multiplier(value: float) -> str:
    """A multiplier as the game's ``NotateNumber(..., "MultiplierInfo")`` writes it.

    Two decimals always, a whole million shortened to ``M``: 2 is ``2.00``, 1.3
    is ``1.30``. The game's trailing ``#`` is dropped, as the sushi screen drops
    it.
    """
    if value > 1e6:
        return f"{round(value / 1e6 * 100) / 100:.2f}M"
    return f"{round(value * 100) / 100:.2f}"


def _sushi_unlock(text: str, bonus: float) -> str:
    """A sushi's unlock sentence with its number in, as the Bonus screen draws it.

    ``{`` is the bonus, rounded. ``}`` is the multiplier ``1 + bonus/100``. Both
    come from the game's own drawing of `Research[36]` against `Research[37]`.
    """
    return text.replace("{", str(round(bonus))).replace(
        "}", _multiplier(1 + bonus / 100)
    )


def sushi_rows(source: Source) -> list[dict[str, Any]]:
    """Every sushi, by tier.

    ``tier`` counts from 1, which is what the wiki numbers the pictures by:
    ``Sushi Station Sushi 1.png`` is Fish Eggs, the game's row 0.
    ``unlockBonus`` is the sentence the Bonus screen draws, numbers filled in.
    ``knowledge`` is the game's label, marks left in. ``knowledgeCurve`` is
    what its mark stands for, per knowledge level (``{`` and ``^`` the value,
    ``}`` one plus it in hundredths), and ``perfectedTimes`` how many times that a
    perfected sushi gives; both are absent where the game's rule could not be
    run.
    """
    sushi = source.repo(Sushi)
    rows: list[dict[str, Any]] = []
    for one in sushi.as_list:
        name = str(one.name)
        gives = sushi.part(one, SushiKnowledgeBonusRepo)
        rows.append(
            {
                "tier": int(one.index) + 1,
                "name": name,
                "nameKey": name_key(name),
                "unlockBonus": _sushi_unlock(
                    str(one.unlock_description), float(one.unlock_bonus)
                ),
                "bonus": whole(one.unlock_bonus),
                "knowledgeCategory": one.knowledge_category,
                "knowledge": str(one.knowledge_label),
                "knowledgeBase": whole(one.knowledge_base),
            }
        )
        if gives is not None and gives.per_level:
            rows[-1]["knowledgeCurve"] = curve("add", per=float(gives.per_level))
            rows[-1]["perfectedTimes"] = whole(float(gives.perfected_per_level) / float(gives.per_level))
    rows.sort(key=lambda row: row["tier"])
    return rows


def _sushi_research_level(slot: int) -> int:
    """The Research level the upgrade in ``slot`` needs: the game's ``UpgLvREQ``."""
    return math.floor(
        1
        + min(2, slot)
        + min(4, slot)
        + 3 * slot
        - max(0, slot - 4)
        - max(0, slot - 8)
        + slot // 6
        + slot // 17
    )


#: ``UpgCost``, read with an upgrade's level as ``L``: the level of the row the
#: Upgrades screen lists in place ``t`` (``Research[32][t]``).
COST = CostRead(SUSHI_COST, "UpgCost", "Sushi[2][CustomLists.h.Research[32][t]]")

#: Every discount ``UpgCost`` reads, at none: the upgrade, knowledge, Jelly and
#: Royal Guardian discounts read a save.
NO_DISCOUNTS: dict[str, object] = {
    'SushiStuff("UpgradeQTY",36,0)': 0,
    'SushiStuff("RoG_BonusQTY",26,0)': 0,
    'SushiStuff("RoG_BonusQTY",44,0)': 0,
    'SushiStuff("KnowledgeBonusTOT",6,0)': 0,
    'JellyOperation("RoG_BonusQTY",18,0)': 0,
}


def sushi_cost(source: Source, slot: int, row: int, multiplier: float, exponent: float, most: int | None) -> RuleCost:
    """What the upgrade in game row ``row``, listed in place ``slot``, costs by level, before discounts."""
    lists = {"h": {"Research": {32: {slot: row}}, "SushiUPG": {row: {2: exponent, 4: multiplier}}}}
    return COST.price(source, [slot, 0], {**NO_DISCOUNTS, "CustomLists": lists}, most)


def _sushi_costs(cost: RuleCost, most: int | None) -> tuple[str | None, str | None]:
    """What the first level and every level cost: ``firstCost`` and ``costToMax``.

    None for an upgrade the game never lets be bought (a max of 0); the second
    is None where the upgrade has no limit.
    """
    if most == 0:
        return None, None
    first = price(Fraction(cost.at(0)))
    return first, None if most is None else price(Fraction(cost.total(0, most)))


def sushi_upgrade_rows(source: Source) -> list[dict[str, Any]]:
    """Every upgrade to the station, in the order the Upgrades screen lists them.

    ``order`` counts from 1. ``row`` is the game's own row, which is what the
    wiki names the pictures by: ``SushiUpg41.png`` is Hourly Wage Meter, listed
    first. ``maxLevel`` is the game's own number; a row above 998, which the
    game never stops, has no ``costToMax``.
    ``costExponent`` and ``costMultiplier`` are the table's own columns; a
    multiplier of 0 is read by the game as 1. ``firstCost`` and ``costToMax``
    are the game's prices from them (see :func:`_sushi_costs`).
    ``curve`` is what the description's ``{`` stands for (and ``}``, one plus
    it in hundredths). Its ``$`` is ``dollarCurve`` where the screen fills it
    from the upgrade's own level, ``dollarValue`` where it fills a constant
    (the station's multipliers on it read a save), and ``dollarReadsSave``
    where the number is the station's own state; a row the screen does not
    fill has none of the three.
    """
    dollars = {int(one.row): one for one in source.repo(SushiUpgradeFillsRepo).as_list}
    caps = upgrade_caps(source, *SUSHI, row_tops(source, *SUSHI, SUSHI_NO_LIMIT))
    rows: list[dict[str, Any]] = []
    for at, one in enumerate(source.repo(SushiStationUpgradeRepo).as_list):
        name = str(one.name)
        slot = int(one.display_order)
        most = int(one.max_level)
        limit = None if most > SUSHI_NO_LIMIT else most
        cost = (sushi_cost(source, slot, at, float(one.cost_multiplier), float(one.cost_exponent), limit)
                if slot >= 0 and most != 0 else None)
        first, total = _sushi_costs(cost, limit) if cost is not None else (None, None)
        rows.append(
            {
                "order": slot + 1 if slot >= 0 else None,
                "row": at,
                "name": name,
                "nameKey": name_key(name),
                "description": str(one.description),
                "researchLevel": _sushi_research_level(slot) if slot >= 0 else None,
                "bonusPerLevel": whole(one.bonus_per_level),
                "maxLevel": most,
                "costExponent": whole(one.cost_exponent),
                "costMultiplier": whole(one.cost_multiplier),
                "firstCost": first,
                "costToMax": total,
                "costFormula": cost.formula if cost is not None else None,
                "curve": curve("add", per=float(one.bonus_per_level)),
                **cap_fields(caps.of(at)),
                **_dollar(dollars.get(at)),
            }
        )
    rows.sort(key=lambda row: (row["order"] is None, row["order"] or 0, row["row"]))
    return rows


def _dollar(fill: SushiUpgradeFill | None) -> dict[str, Any]:
    """An upgrade's ``$`` as its row publishes it; see :func:`sushi_upgrade_rows`."""
    if fill is None:
        return {}
    found = fill.curve
    if found is None:
        return noted({"dollarReadsSave": True}, fill)
    if found.kind == "constant":
        return noted({"dollarValue": whole(found.base)}, fill)
    return noted({"dollarCurve": fitted_curve(found)}, fill)



def _payload(source: Source, version: str) -> dict[str, Any]:
    """The sushi and the station's upgrades."""
    sushi = sushi_rows(source)
    upgrades = sushi_upgrade_rows(source)
    return {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "sushi": len(sushi),
            "upgrades": len(upgrades),
        },
        "sushi": sushi,
        "upgrades": upgrades,
    }


class SushiStation(Subject):
    """``Module:SushiStation/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:SushiStation`` draws them itself."""

    place = Place("Sushi Station")

    sushi = Table("_sushi_rows", key="name", notes=False)
    upgrades = Table("_upgrades_rows", key="name", notes=False)

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def _sushi_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["sushi"])

    def _upgrades_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["upgrades"])
