"""The spice combinations that unlock each Cooking meal, searched with the game's rule."""

from __future__ import annotations

import itertools
from typing import Any

from idleonwikibot.facts.world_4.cooking.recipe_rules import (
    RECIPE_RULES,
    RecipeRulesRecord,
)
from idleonwikibot.models.world_4.cooking.cooking_recipe import (
    CookingRecipe,
    CookingRecipeCombo,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.overrides.constants.world_4.cooking import REQUIREMENT
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.world_4.cooking.meals.cooking_meal_repo import CookingMealRepo

#: The most spices a table holds.
SLOTS = section_column(4)

#: The `MealINFO` column `CookingMealRepo` reads as ``cooking_req``.


def possible(spices: tuple[int, ...], singles: list[int], rules: RecipeRulesRecord) -> list[int]:
    """The meals a table with ``spices`` can unlock, ascending (``PossibleRecipes2``)."""
    found = [singles[one] for one in spices]
    total = sum(spices)
    if total < rules.first_below:
        shifted = min(rules.first_most, total)
    elif total < rules.second_below:
        shifted = min(rules.second_most, total - rules.second_less)
    else:
        shifted = total - rules.third_less
    if shifted > 0.5:
        width = min(len(spices), rules.window)
        for at in range(width):
            meal = min(rules.last_meal, max(0, shifted + at - (width - 1) // 2))
            if meal not in found and meal not in singles:
                found.append(meal)
    return sorted(found)


def chances(meals: list[int], odds: list[float]) -> list[float]:
    """Each meal's chance, rolled from the last down, the first success winning."""
    out = [0.0] * len(meals)
    missed = 1.0
    for at in range(len(meals) - 1, -1, -1):
        out[at] = missed * odds[at]
        missed *= 1 - odds[at]
    return out


class CookingRecipeRepo(Repository[CookingRecipe]):
    """Every meal a table can unlock, keyed by the meal's index, with its best combinations.

    Every combination of one to four different spices is tried with the
    ``recipe_rules`` code fact's rule; the spices' own meals and the roll's odds
    are the `RANDOlist` entries it names, and a meal's fire need is its
    `CookingMealRepo` requirement. See :class:`CookingRecipe` for which
    combination is best and how ties go.

    A build extracted before the fact existed holds nothing here.
    """
    place = Place("Cooking", plumbing=True)

    rando: RandoListRepo
    meals: CookingMealRepo

    def build(self) -> None:
        rules = self.fact(RECIPE_RULES)
        if rules is None:
            return
        if rules.fire_column != REQUIREMENT:
            self.version.problem(f"{RECIPE_RULES.name}: fire reads MealINFO column {rules.fire_column}, "
                                 f"not the requirement ({REQUIREMENT})")
            return
        lists = self.rando.as_list
        singles = [int(one) for one in lists[rules.singles].elements]
        odds = [float(one) for one in lists[rules.odds].elements]
        needs = [float(one.cooking_req) for one in self.meals.as_list]
        best: dict[int, dict[str, tuple[tuple[Any, ...], CookingRecipeCombo]]] = {}
        for count in range(1, SLOTS + 1):
            for spices in itertools.combinations(range(len(singles)), count):
                meals = possible(spices, singles, rules)
                top = meals[-1]
                fire = (rules.fire_times * needs[min(rules.fire_cap, top)]
                        * rules.fire_growth ** max(0, top - rules.fire_cap))
                for meal, chance in zip(meals, chances(meals, odds), strict=True):
                    combo = CookingRecipeCombo(spices=list(spices), fire=fire, chance=chance)
                    keys = {
                        "best_luck": (-chance, fire, spices[-1], count, spices),
                        "best_fire": (fire, -chance, spices[-1], count, spices),
                        "earliest": (spices[-1], -chance, fire, count, spices),
                    }
                    held = best.setdefault(meal, {})
                    for name, key in keys.items():
                        if name not in held or key < held[name][0]:
                            held[name] = (key, combo)
        for meal in sorted(best):
            self.add(str(meal), CookingRecipe(meal=meal, **{name: pair[1] for name, pair in best[meal].items()}))
