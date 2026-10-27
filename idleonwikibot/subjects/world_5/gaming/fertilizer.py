"""The Gaming fertilizer upgrades and their formulas."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.world_5.gaming.gaming_fertilizer.gaming_fertilizer_repo import (
    SERVER_VAR,
    GamingFertilizerRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_fertilizer.gaming_upgrade_repo import (
    GamingUpgradeRepo,
)


def fertilizer_formulas(server: float) -> list[tuple[str, str, str, str]]:
    """Each Fertilizer upgrade's ``(costFormula, effectFormula, effectFill, effectUnit)`` on ``L``.

    From ``GamingStatType``'s ``FertilizerUpgCosts`` (by upgrade),
    ``SproutValueBase``, ``SproutGrowthTime`` and ``SproutCapacity``, with every
    bonus but the level at none. ``server`` is ``GamingFertCostExpA``, which the
    game clamps to a base of 1.13 to 1.25, written as the game computes it so
    the base is the game's to the last bit. ``effectFill`` is what the game's
    text writes at its ``{``, for a reader, and ``effectUnit`` what the effect
    counts. :func:`fertilizer` refuses a formula
    that disagrees with `GamingFertilizerRepo`, which runs the game's own rules.
    """
    base = f"min(1.25, max(1.13, 1 + {number(server)} / 1000))"
    value_cost = (f"(1 + (3 * L + pow(L, 2))) * pow({base} + "
                  "max(0, min(0.15, 0.18 * (L - 50) / (L + 100))), L)")
    capacity_cost = ("ifless(L, 11, (25 * (L + 1) + pow(L + 1, 3)) * pow(5 + 3.7 * L, L), "
                     "9999 * pow(10, 39 + 2 * L))")
    return [
        (check(value_cost), check("(1 + 4 * L) * pow(1.065, L)"), "{(1 + 4 × level) × 1.065^level} bits", "bits"),
        (check("(2 + (5 * L + pow(L, 2))) * pow(1.22, L)"), check("5000 / (1 + 2 * L / 100)"),
         "{5,000 ÷ (1 + 0.02 × level)} seconds", "seconds"),
        (check(capacity_cost), check("jsround(min(24, 3 + L))"), "{3 + level, at most 24}", "sprouts"),
    ]


def fertilizer(source: Source) -> tuple[list[dict[str, Any]], dict[str, Any] | None]:
    """The three Fertilizer upgrades, and the server reading Sprout Value's price uses.

    Raises:
        ValueError: If a published formula disagrees with the game's rule at a
            level `GamingFertilizerRepo` holds.
    """
    reading = source.repo(ServerVarRepo).get(SERVER_VAR)
    levels = source.repo(GamingFertilizerRepo)
    if reading is None or not levels.as_list:
        return [], None
    if not isinstance(reading.value, int | float):
        raise ValueError(f"{SERVER_VAR} is {reading.value!r}, not a number")
    formulas = fertilizer_formulas(float(reading.value))
    for one in levels.as_list:
        cost, effect, _, _ = formulas[one.upgrade]
        for formula, game in ((cost, one.cost), (effect, one.effect)):
            if cost_formula.at(formula, one.level) != game:
                raise ValueError(f"Fertilizer {one.upgrade} at level {one.level}: {formula} is not the game's {game}")
    rows = []
    for index, upgrade in enumerate(source.repo(GamingUpgradeRepo).as_list):
        first = levels.require(f"{index}:0")
        cost, effect, fill, unit = formulas[index]
        rows.append({"index": index, "name": spaced(upgrade.name), "text": spaced(upgrade.desc),
                     "costFormula": cost, "effectFormula": effect, "effectFill": fill, "effectUnit": unit,
                     "firstCost": first.cost, "firstEffect": first.effect, "maxLevel": first.max_level})
    return rows, {"name": SERVER_VAR, "value": reading.value, "taken": reading.taken}
