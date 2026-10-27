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
import re
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_4.cooking.cooking_kitchen_facts import CookingKitchenFacts
from idleonwikibot.repos.world_4.cooking.cooking_mastery.cooking_mastery_repo import (
    CookingMasteryRepo,
)
from idleonwikibot.repos.world_4.cooking.cooking_meal_level_cost_repo import (
    CookingMealLevelCostRepo,
)
from idleonwikibot.repos.world_4.cooking.cooking_recipe_repo import CookingRecipeRepo
from idleonwikibot.repos.world_4.cooking.cooking_ribbon_repo import CookingRibbonRepo
from idleonwikibot.repos.world_4.cooking.cooking_spice_repo import CookingSpiceRepo
from idleonwikibot.repos.world_4.cooking.meals.cooking_meal_repo import CookingMealRepo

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
        {"name": spaced(one.name), "text": spaced(one.bonus_text), "per_level": one.bonus_qty,
         "flavour": spaced(one.description)}
        for one in source.repo(CookingMealRepo).as_list
    ]


def _times(value: float) -> float:
    """A multiplier as the page writes it: to two decimals."""
    return math.floor(value * 100 + 0.5) / 100


#: The yellow points a meal's multiplier is drawn to.
MASTERY_POINTS = pending(20)

#: The clause of a flavour's hover that reads the player's own progress back
#: (", which is currently $ ladles used"): a page has no player to read.
READOUT = re.compile(r",\s*which is currently[^.]*")


def _flavour_text(text: str) -> str:
    """A flavour's hover as a page says it: its first line, without the clause
    that reads the player's progress back."""
    return READOUT.sub("", text.split("@")[0]).strip()


#: The flavours that multiply Cooking Mastery EXP, by their place in the game's
#: order, each with the page box of its level and what its amount is multiplied
#: by (``BonusAmountcook``'s branches): the ladles' log, the account's Cooking LV
#: above a floor, Divorce Cake's level above a floor, the ribbons' total rank,
#: and the mastery rank as the screen shows it. SMOKY (3) is a rank-up chance.
EXP_FLAVOURS = {0: "masterySalty", 1: "masterySpicy", 2: "masterySweet", 4: "masterySour", 5: "masterySavory"}

#: The page boxes the combined calculator reads, with their labels.
MASTERY_INPUTS = (
    ("masterySalty", "SALTY LV"), ("masterySpicy", "SPICY LV"), ("masterySweet", "SWEET LV"),
    ("masterySour", "SOUR LV"), ("masterySavory", "SAVORY LV"), ("masteryLadles", "Ladles used"),
    ("masteryCookingLv", "Account Cooking LV"), ("masteryCakeLv", "Divorce Cake LV"),
    ("masteryRibbons", "Total ribbon ranks"), ("masteryRank", "Mastery Rank"),
)


#: The combinations a recipe row compares, by the field naming each.
COMBOS = ("luck", "fire", "earliest")


#: The rule that raises every meal's max level past its base.
MEAL_MAX = "CookingR.CookingMealMaxLVlol"


class Cooking(Subject):
    """Cooking's meals, recipes, ribbons, kitchens and meal levels.

    Every table is laid out by ``Module:Cooking``; the rows are data.
    """

    place = Place("Cooking")

    meals = Table("meal_rows", key="name")
    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")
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
    # Cooking Mastery's yellow points: a meal's multiplier for each number of
    # points spent on it, to 20; ``values`` holds it as a formula of ``L``.
    mastery_points = Table("mastery_point_rows", key="points", notes=False, values="mastery_point_values")
    # Cooking Mastery's pink flavours: the screen's rank that unlocks each, what
    # a level adds, and the game's hover; ``curve`` is the bonus by level where it
    # is not simply the amount times the level (SMOKY's rank-up chance, a decay).
    mastery_flavours = Table("mastery_flavour_rows", key="flavour", notes=False, values="mastery_flavour_values")

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """The meal levels' board is ``plates``, as its notes name it."""
        return ("plates", args) if function == "levels" else (function, args)

    def meal_rows(self) -> list[dict[str, Any]]:
        """Each meal, with the max level every meal reaches with each source at its most."""
        most = max_level(self.source, MEAL_MAX)["most"]
        return [{**one, "max_level": None if most is None else round(most)} for one in _meals(self.source)]

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """What raises every meal's max level past its base (:mod:`core.wiki.max_levels`)."""
        return {"meal": max_level(self.source, MEAL_MAX)}

    def recipe_rows(self) -> list[dict[str, Any]]:
        meals = _meals(self.source)
        spices = list(self.source.repo(CookingSpiceRepo).as_list)
        out = []
        for one in self.source.repo(CookingRecipeRepo).as_list:
            row: dict[str, Any] = {"meal": meals[one.meal]["name"] if one.meal < len(meals) else f"Meal {one.meal}"}
            for name, found in zip(COMBOS, (one.best_luck, one.best_fire, one.earliest), strict=True):
                row[f"{name}_fire"] = found.fire if found else None
                row[f"{name}_chance"] = found.chance if found else None
                row[f"{name}_spices"] = [{"fight": spaced(spices[index].fight)} for index in found.spices] if found else []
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
                row[f"{name}_fight"] = spaced(spices[index].fight) if index < len(spices) else None
                row[f"{name}_fallback"] = f"Spice {index + 1}"
            out.append(row)
        return out

    def mastery_point_values(self) -> dict[str, Any]:
        """A meal's multiplier for ``L`` yellow points, as a formula."""
        rules = self.source.repo(CookingMasteryRepo).meal_rules
        if rules is None:
            return {}
        return {"multiplier": check(f"1 + {rules.pct:g} * L / (L + {rules.soften:g}) / {rules.pct:g}")}

    def mastery_point_rows(self) -> list[dict[str, Any]]:
        mastery = self.source.repo(CookingMasteryRepo)
        out = []
        for points in range(1, MASTERY_POINTS + 1):
            multiplier = mastery.meal_multiplier(points)
            if multiplier is None:
                return []
            out.append({"points": points, "multiplier": math.floor(multiplier * 1000 + 0.5) / 1000})
        return out

    def mastery_flavour_values(self) -> dict[str, Any]:
        """The calculator combining the EXP flavours: each page box, and the product
        of their multipliers as a formula of the boxes."""
        mastery = self.source.repo(CookingMasteryRepo)
        scaling = mastery.scaling
        held = {one.index: one for one in mastery.as_list}
        if scaling is None or any(index not in held for index in EXP_FLAVOURS):
            return {}
        by = {
            0: "log(max(masteryLadles, 1)) / log(10)",
            1: f"max(0, masteryCookingLv - {scaling.spicy_above:g})",
            2: f"max(0, masteryCakeLv - {scaling.sweet_above:g})",
            4: "masteryRibbons",
            5: "masteryRank",
        }
        terms = [f"(1 + {float(held[index].per_level):g} * {box} * {by[index]} / 100)"
                 for index, box in EXP_FLAVOURS.items()]
        return {"combined": check(" * ".join(terms)), "inputs": [list(one) for one in MASTERY_INPUTS]}

    def mastery_flavour_rows(self) -> list[dict[str, Any]]:
        mastery = self.source.repo(CookingMasteryRepo)
        scaling = mastery.scaling
        out = []
        for one in mastery.as_list:
            row: dict[str, Any] = {
                # The screen draws the rank as the requirement plus one.
                "flavour": one.name, "rank": int(one.rank) + 1, "per_level": one.per_level,
                "text": _flavour_text(one.text),
            }
            if "$" in row["text"] and scaling is not None:
                # scale * a*L / (soften + a*L) is scale * L / (soften/a + L).
                row["curve"] = {"kind": "decay", "x1": scaling.smoky_scale,
                                "x2": scaling.smoky_soften / float(one.per_level)}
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
