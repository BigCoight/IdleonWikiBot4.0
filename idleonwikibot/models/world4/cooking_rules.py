"""Cooking's loose constants: what spices lead to and the odds of a new recipe."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class CookingRules(Model):
    """Cooking's loose constants: what spices lead to and the odds of a new recipe.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: `PossibleRecipes2`: the recipe number a spice in a table's slot adds to the possible recipes, by spice.
    spice_recipe_numbers: list[int]
    #: `CookingNewRecipeOdds(t)`: the base odds of a new recipe for `t`, before luck and fire level.
    new_recipe_odds: list[float]

    def render(self) -> str:
        return "CookingRules"
