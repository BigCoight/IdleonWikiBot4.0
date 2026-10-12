"""``Module:Cooking/data.json``: Cooking's meals, recipes, ribbons and kitchens.

- **Meals** (`CookingMealRepo`): each meal in the game's order, with its bonus text,
  amount per level and flavour text.
- **Spices** (`CookingSpiceRepo`): each spice's index, the territory row that
  forages it and that territory's battle name, by which the wiki's notes name
  the territory.
- **Recipes** (`CookingRecipeRepo`): each meal a table can unlock and its three
  best spice combinations (by chance, by fire, by earliest spices), each with
  its spices, fire and chance before bonuses.
- **Ribbons** (`CookingRibbonRepo`): every rank's multiplier alone, with the
  Emperor set, with the Equinox dream, with both, and with the Jelly Operator
  bonus too, and the rank-1 ribbons it takes; ``ribbonBonuses`` holds the
  game's text for each of the three.
- **Kitchens** (`CookingKitchenFacts`): each kitchen in unlock order, its coin
  cost (none for the first) and the spice each of its three upgrades costs.
- **Meal levels** (`CookingMealLevelCostRepo`): from the level a meal starts at
  (1) to the highest it reaches, the meals each level-up costs and the running
  total from level 1, with no reductions; ``mealLevelFormula`` is a level-up
  from level ``L`` as a formula, for a calculator. Entry ``i`` is the step from level
  ``i`` to ``i + 1``.

Every table is data only: ``Module:Cooking`` lays each out (the meal levels a
board of plates; a spice drawn by the wiki's name for the territory that
forages it, a renamed meal by its Meals note).
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world4.cooking_kitchen_facts import CookingKitchenFacts
from idleonwikibot.repos.world4.cooking_meal_level_cost_repo import (
    CookingMealLevelCostRepo,
)
from idleonwikibot.repos.world4.cooking_meal_repo import CookingMealRepo
from idleonwikibot.repos.world4.cooking_recipe_repo import CookingRecipeRepo
from idleonwikibot.repos.world4.cooking_ribbon_repo import CookingRibbonRepo
from idleonwikibot.repos.world4.cooking_spice_repo import CookingSpiceRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


#: A meal's level-up from level ``L``, with no reductions: the game's
#: ``CookingMenuMealCosts``, the same for every meal.
MEAL_LEVEL_FORMULA = check(
    "pow(10, 22 * floor((L + 1000) / 1111)) * (10 + L + pow(L, 2)) * pow(1.2 + 0.05 * L, L)"
    " * pow(1 + 0.4 * floor((L + 1000) / 1111), L)"
)


def _meal_levels(source: Source) -> list[dict[str, Any]]:
    """Each level-up from level 1, its cost and the total paid since level 1."""
    out, total = [], 0.0
    for one in source.repo(CookingMealLevelCostRepo).as_list:
        if one.level < 1:
            continue
        total += float(one.cost)
        out.append({"level": one.level, "cost": one.cost, "total": total})
    return out


def _meals(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": said(one.name), "text": said(one.bonus_text), "per_level": one.bonus_qty,
         "flavour": said(one.description)}
        for one in source.repo(CookingMealRepo).as_list
    ]


def _times(value: float) -> float:
    """A multiplier as the page writes it: to two decimals."""
    return math.floor(value * 100 + 0.5) / 100


#: The combinations a recipe row compares, by the field naming each.
COMBOS = ("luck", "fire", "earliest")


class Cooking(Subject):
    """Cooking's meals, recipes, ribbons, kitchens and meal levels.

    Every table is laid out by ``Module:Cooking``; the rows are data.
    """

    meals = Table("meal_rows", key="name")
    # Every meal a table can unlock and three spice combinations for it, from the
    # game's own rule: the highest chance, the lowest fire, and the earliest
    # spices; a chance is the table's roll before its luck and fire levels.
    recipes = Table("recipe_rows", key="meal", notes=False)
    # Every ribbon rank: the multiplier alone, the step from the rank before, the
    # rank-1 ribbons it merges from, and with each of the three bonuses the game
    # adds; ``values`` holds the game's text for each bonus.
    ribbons = Table("ribbon_rows", key="rank", notes=False, values="ribbon_values", pictures=("picture",))
    # Each kitchen's coin cost and the spice each upgrade costs: ``*_fight`` the
    # foraging territory's battle name, which the wiki's notes name it by.
    kitchens = Table("kitchen_rows", key="kitchen", notes=False)
    # A plate per meal level: level 1 is where a meal starts and costs nothing.
    # ``values`` holds a level-up's cost and the total to a level, as formulas.
    plates = Table("plate_rows", key="plate", values="plate_values", pictures=("picture",))

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """The meal levels' board is ``plates``, as its notes name it."""
        return ("plates", args) if function == "levels" else (function, args)

    def meal_rows(self) -> list[dict[str, Any]]:
        return _meals(self.source)

    def recipe_rows(self) -> list[dict[str, Any]]:
        meals = _meals(self.source)
        spices = list(self.source.repo(CookingSpiceRepo).as_list)
        out = []
        for one in self.source.repo(CookingRecipeRepo).as_list:
            row: dict[str, Any] = {"meal": meals[one.meal]["name"] if one.meal < len(meals) else f"Meal {one.meal}"}
            for name, found in zip(COMBOS, (one.best_luck, one.best_fire, one.earliest), strict=True):
                row[f"{name}_fire"] = found.fire if found else None
                row[f"{name}_chance"] = found.chance if found else None
                row[f"{name}_spices"] = [{"fight": said(spices[index].fight)} for index in found.spices] if found else []
            out.append(row)
        return out

    def ribbon_values(self) -> dict[str, Any]:
        """The game's text for each of the three bonuses: emperor, equinox, jelly;
        and what the marks in two of them stand for: ``emperorMulti`` the Emperor
        text's ``}``, ``jellyAmount`` the Jelly text's ``{``."""
        ribbons = self.source.repo(CookingRibbonRepo)
        texts = ribbons.bonus_texts or {}
        numbers = ribbons.bonus_values or {}
        return {**{name: texts.get(name) for name in ("emperor", "equinox", "jelly")},
                "emperorMulti": numbers.get("emperor"), "jellyAmount": numbers.get("jelly")}

    def ribbon_rows(self) -> list[dict[str, Any]]:
        out, before = [], None
        for one in self.source.repo(CookingRibbonRepo).as_list:
            out.append({
                "rank": one.rank, "picture": f"Ribbon Rank {one.rank}.png", "base": _times(one.base),
                "step": _times(one.base / before) if before else None,
                "ones": one.rank_ones if one.rank > 1 else None,
                "emperor": _times(one.with_emperor), "equinox": _times(one.with_equinox),
                "both": _times(one.with_both), "all": _times(one.with_all),
            })
            before = one.base
        return out

    def kitchen_rows(self) -> list[dict[str, Any]]:
        spices = list(self.source.repo(CookingSpiceRepo).as_list)
        out = []
        for one in self.source.repo(CookingKitchenFacts).as_list:
            row: dict[str, Any] = {"kitchen": one.kitchen, "order": one.kitchen + 1, "coin_cost": one.coin_cost}
            for name, index in (("speed", one.speed_spice), ("fire", one.fire_spice), ("luck", one.luck_spice)):
                row[f"{name}_fight"] = said(spices[index].fight) if index < len(spices) else None
                row[f"{name}_fallback"] = f"Spice {index + 1}"
            out.append(row)
        return out

    def plate_values(self) -> dict[str, Any]:
        """A level-up's cost from level ``L - 1`` and the total from level 1, as formulas."""
        return {"cost": f"atlevel(L - 1, {MEAL_LEVEL_FORMULA})", "total": f"sumlevels(1, L, {MEAL_LEVEL_FORMULA})"}

    def plate_rows(self) -> list[dict[str, Any]]:
        steps = [{"cost": None, "total": None}] + _meal_levels(self.source)
        return [
            {"plate": plate, "level": plate + 1, "row": plate // 10, "column": plate % 10,
             "picture": f"CookingPlate{plate}.png", "cost": one["cost"], "total": one["total"]}
            for plate, one in enumerate(steps)
        ]
