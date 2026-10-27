"""The spice combinations that unlock each Cooking meal."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class CookingRecipeCombo(Model):
    """A set of spices on a table, the fire it needs, and the chance its roll
    unlocks the meal, before any bonus (table luck, fire levels)."""

    #: Spice indices, ascending.
    spices: list[int]
    fire: Numeric
    chance: Numeric


class CookingRecipe(Model):
    """A meal and three combinations that can unlock it.

    ``best_luck`` has the highest chance, ``best_fire`` the lowest fire, and
    ``earliest`` uses only the spices found earliest (the lowest highest spice
    index). Ties go, in turn, to the higher chance, the lower fire, the earlier
    spices, the fewer spices. None where no combination reaches the meal.
    """

    meal: Count
    best_luck: CookingRecipeCombo | None = None
    best_fire: CookingRecipeCombo | None = None
    earliest: CookingRecipeCombo | None = None

    class Meta:
        match_on = "meal"

    def render(self) -> str:
        return f"Meal {self.meal}"
