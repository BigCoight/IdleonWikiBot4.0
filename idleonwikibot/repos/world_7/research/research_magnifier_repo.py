"""A tool the Research grid lets a player place on an observation."""

from __future__ import annotations

from idleonwikibot.models.world_7.research.research_magnifier import ResearchMagnifier
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.entries import in_step
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Research` read in step.
NAME, DESCRIPTION = section_indexes(
    "Research", "ResearchMagnifierName", "MineheadUpgradeFillLevel"
)


class ResearchMagnifierRepo(Repository[ResearchMagnifier]):
    """`Research[7..8]`, keyed by the tool's type.

    The grid's screen draws both entries at the placed tool's type, so entry
    `t` of each is the same tool.
    """

    sections = ("Research",)
    place = Place("Research")

    def build(self) -> None:
        found = in_step(self, "Research", NAME, DESCRIPTION)
        if found is None:
            return
        for index, (name, description) in enumerate(zip(*found, strict=True)):
            try:
                row = ResearchMagnifier(
                    index=index,
                    name=name,
                    description=description,
                )
            except ValueError as error:
                self.version.problem(f"Research[{NAME}][{index}]: {error}")
                continue
            self.add(str(index), row)
