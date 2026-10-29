"""Meal."""

from __future__ import annotations

from idleonwikibot.models.world_4.cooking.meals.cooking_meal import CookingMeal
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class CookingMealRepo(Repository[CookingMeal]):
    rows = Section(CookingMeal, "MealINFO")
    place = Place("Cooking", "Meals")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
