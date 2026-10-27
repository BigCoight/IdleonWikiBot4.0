"""Research grid bonuses."""

from __future__ import annotations

from idleonwikibot.models.world_7.research.research_grid_bonus import ResearchGridBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class ResearchGridBonusRepo(Repository[ResearchGridBonus]):
    sections = ("ResGridSquares",)
    place = Place("Research")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                # The square number is the row's position, not a column of it.
                bonus = ResearchGridBonus.from_row(row, square=index)
            except ValueError as error:
                self.version.problem(f"ResGridSquares row {index}: {error}")
                continue
            self.add(str(index), bonus)
