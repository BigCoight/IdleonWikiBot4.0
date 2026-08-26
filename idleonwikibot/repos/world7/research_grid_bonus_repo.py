"""Research grid bonuses."""

from __future__ import annotations

from idleonwikibot.models.world7.research_grid_bonus import ResearchGridBonus
from idleonwikibot.repos.base import Repository


class ResearchGridBonusRepo(Repository[ResearchGridBonus]):
    sections = ("ResGridSquares",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                # The square number is the row's position, prepended so the model
                # can carry it like any other column.
                bonus = ResearchGridBonus.from_row([str(index), *row])
            except ValueError as error:
                self.version.problem(f"ResGridSquares row {index}: {error}")
                continue
            self.add(str(index), bonus)
