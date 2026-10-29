"""The occurrences."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.occurrence import Occurrence
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class OccurrenceRepo(Repository[Occurrence]):
    """`Occurrences`, keyed by the occurrence's name.

    A whole content system nothing had read: eighty named secrets, each with a
    riddle saying roughly where it is. Found by sweeping the tables no
    repository declares.
    """

    rows = Section(Occurrence, "Occurrences")
    place = Place("The Caverns")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
