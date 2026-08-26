"""Meal."""

from __future__ import annotations

from idleonwikibot.models.world4.meal import Meal
from idleonwikibot.repos.base import Repository


class MealRepo(Repository[Meal]):
    sections = ("MealINFO",)
    category = "Worlds/4"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Meal.from_row(raw)
            except ValueError as error:
                self.version.problem(f"MealINFO row {index}: {error}")
                continue
            self.add(str(row.name), row)
