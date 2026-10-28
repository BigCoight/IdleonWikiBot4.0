"""Which skill Crystal Countdown picks and which god Polytheism links, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.talents.talent_picks import TALENT_PICKS, TalentPicksRecord
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row's key.
KEY = "picks"


class TalentPickFacts(Repository[TalentPicksRecord]):
    """`talent_picks`, one row. A build extracted before the fact existed holds nothing here."""

    place = Place("Talents")
    facts_optional = True

    def build(self) -> None:
        found = self.fact(TALENT_PICKS)
        if found is not None:
            self.add(KEY, found)

    def row(self) -> TalentPicksRecord | None:
        """The row, or None for a build that predates the fact."""
        return self.get(KEY)
