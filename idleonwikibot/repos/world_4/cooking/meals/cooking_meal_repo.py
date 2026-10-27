"""Meal."""

from __future__ import annotations

from idleonwikibot.models.world_4.cooking.meals.cooking_meal import CookingMeal
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CookingMealRepo(Repository[CookingMeal]):
    sections = ("MealINFO",)
    place = Place("Cooking", "Meals")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = CookingMeal.from_row(raw)
            except ValueError as error:
                self.version.problem(f"MealINFO row {index}: {error}")
                continue
            self.add(str(row.name), row)
