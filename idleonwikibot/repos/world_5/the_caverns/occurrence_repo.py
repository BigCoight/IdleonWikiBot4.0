"""The occurrences."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.occurrence import Occurrence
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class OccurrenceRepo(Repository[Occurrence]):
    """`Occurrences`, keyed by the occurrence's name.

    A whole content system nothing had read: eighty named secrets, each with a
    riddle saying roughly where it is. Found by sweeping the tables no
    repository declares.
    """

    sections = ("Occurrences",)
    place = Place("The Caverns")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                found = Occurrence.from_row(row)
            except ValueError as error:
                self.version.problem(f"Occurrences row {index}: {error}")
                continue
            self.add(str(found.name), found)
