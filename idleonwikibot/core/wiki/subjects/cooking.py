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
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world4.cooking_recipe import CookingRecipeCombo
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


def combo(one: CookingRecipeCombo | None) -> dict[str, object] | None:
    """A combination as the page draws it: spice indices, fire, chance."""
    if one is None:
        return None
    return {"spices": one.spices, "fire": one.fire, "chance": one.chance}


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


def cooking_data(source: Source, version: str) -> DataPage:
    """Cooking's meals."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "meals": [
            {
                "name": said(one.name),
                "text": said(one.bonus_text),
                "perLevel": one.bonus_qty,
                "flavour": said(one.description),
            }
            for one in source.repo(CookingMealRepo).as_list
        ],
        "spices": [
            {"index": one.index, "territory": one.territory, "fight": said(one.fight)}
            for one in source.repo(CookingSpiceRepo).as_list
        ],
        "recipes": [
            {"meal": one.meal, "luck": combo(one.best_luck), "fire": combo(one.best_fire),
             "earliest": combo(one.earliest)}
            for one in source.repo(CookingRecipeRepo).as_list
        ],
        "ribbons": [
            {"rank": one.rank, "base": one.base, "emperor": one.with_emperor,
             "equinox": one.with_equinox, "both": one.with_both, "all": one.with_all,
             "rankOnes": one.rank_ones}
            for one in source.repo(CookingRibbonRepo).as_list
        ],
        "ribbonBonuses": source.repo(CookingRibbonRepo).bonus_texts,
        "kitchens": [
            {"kitchen": one.kitchen, "coinCost": one.coin_cost,
             "speed": one.speed_spice, "fire": one.fire_spice, "luck": one.luck_spice}
            for one in source.repo(CookingKitchenFacts).as_list
        ],
        "mealLevels": _meal_levels(source),
        "mealLevelFormula": MEAL_LEVEL_FORMULA,
    }
    return DataPage(
        title="Module:Cooking/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Cooking-data.json",
    )
