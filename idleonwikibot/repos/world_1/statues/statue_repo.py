"""Statue."""

from __future__ import annotations

from idleonwikibot.models.world_1.statues.statue import StatueData
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class StatueRepo(Repository[StatueData]):
    sections = ("StatueInfo",)
    place = Place("Statues")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = StatueData.from_row(raw)
            except ValueError as error:
                self.version.problem(f"StatueInfo row {index}: {error}")
                continue
            self.add(f"{index}", row)
