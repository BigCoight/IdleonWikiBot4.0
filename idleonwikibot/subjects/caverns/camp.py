"""The villagers' own tables: Minau's measurements, Bolaia's studies, the Well's sediments."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.cost_formula import number as formula_number
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world5.measurement_rules import MeasurementRulesRecord
from idleonwikibot.repos.world5.hole.bolaia_study_repo import BolaiaStudyRepo
from idleonwikibot.repos.world5.hole.hole_measurement_repo import HoleMeasurementRepo
from idleonwikibot.repos.world5.hole.measurement_rules_facts import ONLY as MEASURES
from idleonwikibot.repos.world5.hole.measurement_rules_facts import MeasurementRulesFacts
from idleonwikibot.repos.world5.hole.well_sediment_repo import WellSedimentRepo
from idleonwikibot.subjects.caverns.values import UNMADE, game, number, said

#: Studies whose bonus is not the level times the value (``StudyBolaiaBonuses``):
#: Bravery's is ``min(32, 12 + level * value)``, Justice's ``50 + level * value``.
STUDY_BASE = {3: 12, 9: 50}
STUDY_CAP = {3: 32}


def measurement_rows(source: Source) -> list[dict[str, Any]]:
    """Every measurement Minau offers: what it gives, the stat that multiplies
    it, the resource it is paid in, its cost by level, and its multiplier at a
    quantity of its stat (``multiFormula``, on ``L``), where the stat counts."""
    rules = source.repo(MeasurementRulesFacts).by_key.get(MEASURES)
    return [
        {
            "position": one.index,
            "bonus": said(game(one.description)),
            "statIndex": one.stat_index,
            "stat": said(game(one.stat)),
            "currency": one.cost_resource,
            "costFormula": measurement_cost_formula(int(one.index)),
            **({"curve": drawn} if (drawn := fitted_curve(one.bonus_curve)) is not None else {}),
            **({"multiFormula": multi} if (multi := measurement_multi_formula(rules, int(one.stat_index))) else {}),
        }
        for one in source.repo(HoleMeasurementRepo).as_list
    ]


def measurement_multi_formula(rules: MeasurementRulesRecord | None, kind: int) -> str | None:
    """A measurement's multiplier at a quantity ``L`` of its stat: the game's
    ``MeasurementMulti`` on ``x = MeasurementQTYfound``, ``1 + low·x/per`` below
    ``below`` and ``high·(x − below)/per`` more past it, written with ``max``.
    None where the stat counts nothing."""
    x = None if rules is None else rules.types.get(str(kind))
    if x is None or rules is None:
        return None
    low, high, below, per = (formula_number(v) for v in (rules.low, rules.high, rules.below, rules.per))
    return check(f"1 + {low} * ({x}) / {per} + {high} * max(0, ({x}) - {below}) / {per}")


def measurement_cost_formula(position: int) -> str:
    """A measurement's next level at level ``L``, before the Fountain's cut: the
    game's ``MeasurementCost``, ``(250 + 50L) × 1.6^(t − 6⌊t/10⌋) × 1.1^L``."""
    times = 1.6 ** (position - 6 * (position // 10))
    return check(f"(250 + 50 * L) * pow(1.1, L) * {formula_number(times)}")


def study_rows(source: Source) -> list[dict[str, Any]]:
    """Every cavern Bolaia can study, and what a study level gives there.

    A cavern the game has not made (named ``BRUH``) is left out, as is a
    cavern past the list of study bonuses. ``base`` and ``cap`` are set on the
    two studies that have them.
    """
    rows = []
    for one in source.repo(BolaiaStudyRepo).as_list:
        if one.description is None or game(one.cavern) == UNMADE:
            continue
        row: dict[str, Any] = {
            "cavern": one.index,
            "name": said(game(one.cavern)),
            "bonus": said(game(one.description)),
            "perLevel": number(one.bonus_per_level),
        }
        if one.index in STUDY_BASE:
            row["base"] = STUDY_BASE[one.index]
        if one.index in STUDY_CAP:
            row["cap"] = STUDY_CAP[one.index]
        rows.append(row)
    return rows


def sediment_rows(source: Source) -> list[dict[str, Any]]:
    """The Well's sediments, and the rocks cleared that open each."""
    return [
        {"sediment": one.index, "rocks": number(one.rocks_to_clear)}
        for one in source.repo(WellSedimentRepo).as_list
    ]
