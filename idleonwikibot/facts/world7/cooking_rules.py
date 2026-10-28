"""A meal's level-up cost and highest level, a kitchen's price and its upgrades' spices.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

COOKING_RULES = rules_fact(
    "cooking_rules", "CookingR",
    ("CookingMenuMealCosts", "CookingNewKitchenCoinCost", "CookingUpgSpiceCostType", "CookingMealMaxLVlol"),
    "a meal's level-up cost and highest level, a kitchen's price and its upgrades' spices",
    place=Place("Cooking"),
)
