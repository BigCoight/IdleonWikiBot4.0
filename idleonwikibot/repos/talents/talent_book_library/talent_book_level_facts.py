"""The least and most Talent Book Library level, from ``minBookLv`` and ``maxBookLv``."""

from __future__ import annotations

from idleonwikibot.facts.talents.talent_book_library.talent_book_levels import (
    TALENT_BOOK_LEVELS,
    TalentBookLevelsRecord,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row's key.
KEY = "levels"


class TalentBookLevelFacts(Repository[TalentBookLevelsRecord]):
    """`_customblocks.talent_book_levels`, one row: both formulas and the winner bonus's multipliers."""

    place = Place("Talent Book Library")

    def build(self) -> None:
        found = self.fact(TALENT_BOOK_LEVELS)
        if found is not None:
            self.add(KEY, found)

    def row(self) -> TalentBookLevelsRecord | None:
        """The row, or None for a build that predates the fact."""
        return self.get(KEY)
