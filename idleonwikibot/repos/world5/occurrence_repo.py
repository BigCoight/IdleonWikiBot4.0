"""The occurrences."""

from __future__ import annotations

from idleonwikibot.models.world5.occurrence import Occurrence
from idleonwikibot.repos.base import Repository


class OccurrenceRepo(Repository[Occurrence]):
    """`Occurrences`, keyed by the occurrence's name.

    A whole content system nothing had read: eighty named secrets, each with a
    riddle saying roughly where it is. Found by sweeping the tables no
    repository declares.
    """

    sections = ("Occurrences",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                found = Occurrence.from_row(row)
            except ValueError as error:
                self.version.problem(f"Occurrences row {index}: {error}")
                continue
            self.add(str(found.name), found)
