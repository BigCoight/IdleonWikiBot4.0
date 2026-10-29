"""Research grid bonuses."""

from __future__ import annotations

from idleonwikibot.models.world_7.research.research_grid_bonus import ResearchGridBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class ResearchGridBonusRepo(Repository[ResearchGridBonus]):
    squares = Section(ResearchGridBonus, "ResGridSquares", position="square")
    place = Place("Research")

    def build(self) -> None:
        self.add_rows(self.squares)

