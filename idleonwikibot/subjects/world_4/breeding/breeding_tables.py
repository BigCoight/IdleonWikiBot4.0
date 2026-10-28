"""Breeding's Unlockable Mobs and Upgrade Tab rows for ``Module:Breeding/data.json``.

Helpers of :mod:`.breeding` only, kept apart because the upgrades' formulas
and costs are a page of their own.

**Mobs.** Every breedable mob, by world and the order a world's mobs unlock:
the game breeds a world's next mob once the one before it is found
(``BaseBreedChance``), so a mob's ``from`` is the one before it in its world.
What opens a world's first mob is not in the game's tables; its ``from`` is
left out, for the editors' notes.

**Upgrades.** Each upgrade's text with ``}`` filled per level from its formula
(`BreedingUpgradeEffectFacts`), the bonus at its max level, the Breeding level
it opens at, and what every level costs in all, in Dead DNA and in its meal:
level ``L`` costs ``base * (1 + L) * scale ** L`` of each (``PetUpgCostREAL``).
``effectText`` is the game's line with its ``}`` mark. ``curve`` is the bonus by
level in Module:PerLevel's shape, for a level box to fill. ``bonusFormula`` is
used in its place for a ``power`` bonus, which has no curve.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.curves import PerLevel, curve, per_level
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_4.breeding.breeding_cost_rule import BREEDING_COST
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_4.breeding.breeding_upgrade_effect import (
    BreedingUpgradeEffect,
)
from idleonwikibot.models.world_4.breeding.breeding_upgrades.breeding_upgrade import (
    BreedingUpgrade,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos.account.achievements.achievement_repo import AchievementRepo
from idleonwikibot.repos.world_4.breeding.breeding_gene_repo import BreedingGeneRepo
from idleonwikibot.repos.world_4.breeding.breeding_upgrade_effect_facts import (
    BreedingUpgradeEffectFacts,
)
from idleonwikibot.repos.world_4.breeding.breeding_upgrades.breeding_upgrade_repo import (
    BreedingUpgradeRepo,
)
from idleonwikibot.repos.world_4.breeding.shiny_pets.breeding_pet_repo import (
    BreedingPetRepo,
)
from idleonwikibot.repos.world_4.cooking.meals.cooking_meal_repo import CookingMealRepo

#: A mob row the game fills with nothing: its id.
PLACEHOLDER = "_"


def mobs(source: Source) -> list[dict[str, Any]]:
    """Every breedable mob, by world (from 1) and unlock order."""
    genes = source.repo(BreedingGeneRepo).as_list
    found = sorted((one for one in source.repo(BreedingPetRepo).as_list if one.pet_id != PLACEHOLDER),
                   key=lambda one: (int(one.world), int(one.unlock_order)))
    rows: list[dict[str, Any]] = []
    for one in found:
        row: dict[str, Any] = {
            "world": int(one.world) + 1, "order": int(one.unlock_order), "id": one.pet_id,
            "name": spaced(one.display_name),
            "gene": spaced(genes[one.gene_index].name) if one.gene_index is not None else None,
        }
        if one.shiny_bonus is not None:
            row["shiny"] = spaced(one.shiny_bonus.description)
            row["shinyPerLevel"] = one.shiny_bonus.per_level
        if rows and rows[-1]["world"] == row["world"]:
            row["from"] = rows[-1]["name"]
        rows.append(row)
    return rows


def bonus_at(effect: BreedingUpgradeEffect, level: int) -> float:
    """``PetUpgBONUS`` at ``level``, before an achievement."""
    if effect.kind == "linear":
        return effect.scale * level
    if effect.kind == "one_plus":
        return 1 + effect.scale * level
    return float(math.ceil(effect.scale * float(level) ** float(effect.power or 1)))


def bonus_text(effect: BreedingUpgradeEffect) -> str:
    """The bonus per level in the notation every table uses."""
    if effect.kind == "linear":
        return per_level(effect.scale)
    if effect.kind == "one_plus":
        return per_level(effect.scale, 1)
    return "{ceil(" + figure(effect.scale) + " × level^" + figure(effect.power or 1) + ")}"


def bonus_curve(effect: BreedingUpgradeEffect) -> PerLevel | None:
    """The bonus by level as Module:PerLevel's curve, filling the ``}`` mark:
    ``scale × level``, or ``1 + scale × level``. None for ``power``, which has no curve."""
    if effect.kind == "linear":
        return curve("add", per=effect.scale)
    if effect.kind == "one_plus":
        return curve("add", per=effect.scale, base=1)
    return None


def bonus_formula(effect: BreedingUpgradeEffect) -> str | None:
    """A ``power`` bonus at level ``L``, ``ceil(scale × L^power)``, in the calculator
    gadget's language; None for a kind with a curve."""
    if effect.kind != "power":
        return None
    return check(f"ceil({number(effect.scale)} * pow(L, {number(float(effect.power or 1))}))")


def meal_of(one: BreedingUpgrade) -> int | None:
    """The meal an upgrade is paid in, by index; None for ``Blank``, none."""
    try:
        return int(float(str(one.cost)))
    except ValueError:
        return None


#: ``PetUpgCostREAL``, read with an upgrade's level as ``L``: currency ``s`` 0 is
#: the DNA (columns 4 and 5), 1 the meal (columns 6 and 7).
COST = CostRead(BREEDING_COST, "PetUpgCostREAL", "Breeding[2][i]")
DNA = section_column(0)
MEAL = section_column(1)


def upgrade_cost(source: Source, index: int, one: BreedingUpgrade, currency: int, most: int) -> RuleCost:
    """What upgrade ``index`` costs by level in one currency: the game's ``PetUpgCostREAL``."""
    columns = {4: float(one.base_mat_cost), 5: float(one.cost_mat_scale), 6: float(one.base_cost),
               7: float(one.cost_scale)}
    return COST.price(source, [0, index, currency], {"CustomLists": {"h": {"PetUpgradeINFO": {index: columns}}}},
                      most)


def upgrade_row(source: Source, at: int, one: BreedingUpgrade, effect: BreedingUpgradeEffect, meals: list[str],
                achievements: dict[int, str]) -> dict[str, Any]:
    most = int(one.max_level)
    name = spaced(one.upgrade_name).split("}")[0].strip()
    meal_index = meal_of(one)
    row: dict[str, Any] = {
        "index": effect.index, "name": name, "sprite": f"PetUpg{effect.index - 1}" if effect.index else None,
        "description": spaced(one.description), "unlock": effect.unlock_level, "max": most,
        # The game writes `_` for an upgrade with no effect line (No Upgrade Selected).
        "effect": spaced(one.boost_effect).strip().replace("}", bonus_text(effect)),
        "atMax": bonus_at(effect, most),
        "effectText": spaced(one.boost_effect).strip(),
        "dna": (dna := upgrade_cost(source, at, one, DNA, most)).total(0, most),
        "dnaCostFormula": dna.formula,
    }
    curve, formula = bonus_curve(effect), bonus_formula(effect)
    if curve is not None:
        row["curve"] = curve
    if formula is not None:
        row["bonusFormula"] = formula
    if meal_index is not None:
        row["meal"] = meals[meal_index]
        meal = upgrade_cost(source, at, one, MEAL, most)
        row["mealCost"] = meal.total(0, most)
        row["mealCostFormula"] = meal.formula
    if effect.achievement is not None:
        times = min(effect.most or 1, 1 + (effect.step or 0))
        row["achievement"] = {"name": achievements.get(effect.achievement, ""), "times": times,
                              "atMax": row["atMax"] * times}
    if effect.minehead_max:
        row["mineheadMax"] = True
    return row


def upgrades(source: Source) -> list[dict[str, Any]]:
    """Every Breeding upgrade, in the game's order."""
    effects = {one.index: one for one in source.repo(BreedingUpgradeEffectFacts).as_list}
    if not effects:
        return []
    meals = [spaced(one.name) for one in source.repo(CookingMealRepo).as_list]
    achievements = {at: spaced(one.name) for at, one in enumerate(source.repo(AchievementRepo).as_list)}
    return [upgrade_row(source, at, one, effects[at], meals, achievements)
            for at, one in enumerate(source.repo(BreedingUpgradeRepo).as_list) if at in effects]
