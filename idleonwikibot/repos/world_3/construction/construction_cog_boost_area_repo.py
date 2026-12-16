"""The board areas Construction's boost cogs reach."""

from __future__ import annotations

from idleonwikibot.facts.world_3.construction.cog_areas import COG_BOOST_AREAS
from idleonwikibot.models._core.plain_values import FigureRows, wholes_of
from idleonwikibot.models.world_3.construction.construction_cog_boost_area import (
    ConstructionCogBoostArea,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: An offset is `[dx, dy]`.
PAIR = section_column(2)


class ConstructionCogBoostAreaRepo(Repository[ConstructionCogBoostArea]):
    """`CogMatrices`, keyed by index.

    An offset that is not a pair is refused rather than padded or cut: the
    drawing code adds exactly two numbers to a cell.

    Each entry's area word comes from `_customblocks.cog_boost_areas`, the
    board's own choice of entry by word.
    """

    matrices = Section(FigureRows, "CogMatrices")
    place = Place("Construction", plumbing=True)
    facts_optional = True

    def build(self) -> None:
        found = self.fact(COG_BOOST_AREAS)
        words = {
            area.entry: area.word
            for area in (found.areas if found is not None else [])
            if area.entry is not None
        }
        for index, matrix in self.matrices.items():
            offsets = matrix.values
            if not _pairs(offsets):
                self.version.problem(
                    f"CogMatrices[{index}] is {offsets!r}; expected a list of "
                    f"[dx, dy] pairs"
                )
                continue
            try:
                entry = ConstructionCogBoostArea(
                    index=index, offsets=[wholes_of(one) for one in offsets], area_word=words.get(index)
                )
            except ValueError as error:
                self.version.problem(f"CogMatrices[{index}]: {error}")
                continue
            self.add(str(index), entry)


def _pairs(offsets: list[list[int | float]]) -> bool:
    """Whether every offset is a two-number list."""
    return all(len(one) == PAIR for one in offsets)
