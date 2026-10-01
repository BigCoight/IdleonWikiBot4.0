"""What Research's grid squares are filled with, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.research_grid_fills import ResearchGridFills
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: What the record is filed under inside the section.
FACT = "research_grid_fills"

#: The one row.
ONLY = "grid"


class ResearchGridFillsRepo(Repository[ResearchGridFills]):
    """One row, ``grid``, from the ``research_grid_fills`` code fact: the squares
    whose ``$`` is a number per level, the Legend Talents each Fever square
    raises, and the square filled with a sentence by a companion.

    A build extracted before the fact existed holds nothing here.
    """

    sections = (FACTS,)
    category = "Worlds/7"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        try:
            self.add(ONLY, ResearchGridFills(**found))
        except ValueError as error:
            self.version.problem(f"{FACT}: {error}")
