"""Statue."""

from __future__ import annotations

from idleonwikibot.models.item.statue import StatueData
from idleonwikibot.repos.base import Repository


class StatueRepo(Repository[StatueData]):
    sections = ("StatueInfo",)
    category = "Item"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = StatueData.from_row(raw)
            except ValueError as error:
                self.version.problem(f"StatueInfo row {index}: {error}")
                continue
            self.add(f"{index}", row)
