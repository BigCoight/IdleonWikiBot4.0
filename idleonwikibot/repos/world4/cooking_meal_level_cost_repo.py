"""A meal's level-up cost, run from the game's own rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world4.cooking_meal_level_cost import CookingMealLevelCost
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, RULE = "cooking_rules", "CookingMenuMealCosts"

#: The levels the table holds: the wiki's range. The rule has no ceiling.
LEVELS = range(0, 110)

#: The player's state the rule reads, held at none: the companion that divides
#: the cost, achievement 233, and the dream cloud applied over the upgrades
#: counted in ``OptionsListAccount[193]`` and ``Dream[11]``.
NO_REDUCTIONS: dict[str, Any] = {
    "Companions(162)": 0,
    "AchieveStatus(233)": 0,
    'Dreamstuff("CloudBonus",33)': 0,
    "OptionsListAccount": {193: 0},
    "Dream": {11: 0},
}


class CookingMealLevelCostRepo(Repository[CookingMealLevelCost]):
    """``CookingR("CookingMenuMealCosts")`` per level, keyed by the level, for meal 0.

    Every meal pays the same: the rule reads only the meal's level,
    ``Meals[0][meal]``.
    """

    sections = (FACTS,)
    category = "Worlds/4"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        for level in LEVELS:
            bindings = {**NO_REDUCTIONS, "Meals": [[level]]}
            try:
                cost = rules[RULE].run(0, 0, bindings=bindings)
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            self.add(str(level), CookingMealLevelCost(level=level, cost=cost))
