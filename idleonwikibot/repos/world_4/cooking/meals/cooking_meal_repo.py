"""Meal."""

from __future__ import annotations

from idleonwikibot.models.world_4.cooking.meals.cooking_meal import CookingMeal
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class CookingMealRepo(Repository[CookingMeal]):
    rows = Section(CookingMeal, "MealINFO")
    place = Place("Cooking", "Meals")
    row_key = "name"
