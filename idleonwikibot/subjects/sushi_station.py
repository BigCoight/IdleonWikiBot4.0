"""``Module:SushiStation/data.json``: the sushi and the station's upgrades."""

from __future__ import annotations

import functools
import math
from fractions import Fraction
from typing import Any

from idleonwikibot.core.wiki.cost_formula import geometric as cost_geometric
from idleonwikibot.core.wiki.curves import curve, fitted_curve, whole
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.world7.sushi_upgrade_fills import SushiUpgradeFill
from idleonwikibot.repos.world7.sushi_knowledge_bonus_repo import (
    SushiKnowledgeBonusRepo,
)
from idleonwikibot.repos.world7.sushi_repo import SushiRepo
from idleonwikibot.repos.world7.sushi_station_upgrade_repo import (
    SushiStationUpgradeRepo,
)
from idleonwikibot.repos.world7.sushi_upgrade_fills_repo import SushiUpgradeFillsRepo
from idleonwikibot.subjects.shared import geometric, name_key, price

#: What the sushi station's upgrade table writes as a max level to mean none:
#: `CanWeBuyUpg` lets any level through where the max is above this.
SUSHI_NO_LIMIT = 998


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
    knowledge = {int(one.index): one for one in source.repo(SushiKnowledgeBonusRepo).as_list}
    rows: list[dict[str, Any]] = []
    for one in source.repo(SushiRepo).as_list:
        name = str(one.name)
        gives = knowledge.get(int(one.index))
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


def _sushi_first(slot: int, multiplier: float) -> Fraction:
    """The first level's price of the upgrade in ``slot``, before discounts."""
    scale = Fraction(str(multiplier)) if multiplier else Fraction(1)
    return (
        max(Fraction(1, 10), scale)
        * (5 + slot + max(0, slot - 1) ** 2)
        * (Fraction(3, 2) + Fraction(max(0, slot - 3), 16)) ** max(0, slot - 4)
        * Fraction(13, 10) ** max(0, slot - 20)
    )


def sushi_cost_formula(slot: int, multiplier: float, exponent: float) -> str:
    """The upgrade's next level at level ``L``, before discounts: its first
    level's price × ``exponent^L``, as the game's sushi ``UpgCost``."""
    return cost_geometric(float(_sushi_first(slot, multiplier)), exponent)


def _sushi_costs(
    slot: int, multiplier: float, exponent: float, most: int | None
) -> tuple[str | None, str | None]:
    """What the first level and every level cost, before discounts read from a save.

    From the game's sushi ``UpgCost``, which prices by where the upgrade is
    listed::

        max(0.1, multiplier or 1) * (5 + k + max(0, k-1)**2)
            * (1.5 + max(0, k-3)/16)**max(0, k-4) * 1.3**max(0, k-20)
            * exponent**level

    Left out: the upgrade, knowledge, Jelly and Royal Guardian discounts, which
    read a save. None for an upgrade the game never lets be bought (a max of 0);
    the second is None where the upgrade has no limit.
    """
    if most == 0:
        return None, None
    first = _sushi_first(slot, multiplier)
    if most is None:
        return price(first), None
    ratio = Fraction(str(exponent))
    return price(first), price(geometric(first, ratio, most))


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
    rows: list[dict[str, Any]] = []
    for at, one in enumerate(source.repo(SushiStationUpgradeRepo).as_list):
        name = str(one.name)
        slot = int(one.display_order)
        most = int(one.max_level)
        first, total = (
            _sushi_costs(
                slot,
                float(one.cost_multiplier),
                float(one.cost_exponent),
                None if most > SUSHI_NO_LIMIT else most,
            )
            if slot >= 0
            else (None, None)
        )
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
                "costFormula": (sushi_cost_formula(slot, float(one.cost_multiplier), float(one.cost_exponent))
                                if slot >= 0 and most != 0 else None),
                "curve": curve("add", per=float(one.bonus_per_level)),
            }
        )
        rows[-1].update(_dollar(dollars.get(at)))
    rows.sort(key=lambda row: (row["order"] is None, row["order"] or 0, row["row"]))
    return rows


def _dollar(fill: SushiUpgradeFill | None) -> dict[str, Any]:
    """An upgrade's ``$`` as its row publishes it; see :func:`sushi_upgrade_rows`."""
    if fill is None:
        return {}
    found = fill.curve
    if found is None:
        return {"dollarReadsSave": True}
    if found.kind == "constant":
        return {"dollarValue": whole(found.base)}
    return {"dollarCurve": fitted_curve(found)}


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

    sushi = Table("_sushi_rows", key="name", notes=False)
    upgrades = Table("_upgrades_rows", key="name", notes=False)

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _sushi_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["sushi"])

    def _upgrades_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["upgrades"])

    def module_keys(self) -> dict[str, Any]:
        """The keys the module drew from before it read the tables, kept until
        the module reading the tables is live."""
        return dict(self._found())
