"""The Compass's loose constants: which monsters drop its coins."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.compass_rules import CompassRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "compass"


class CompassRulesRepo(Repository[CompassRules]):
    """The Compass's loose constants: which monsters drop its coins.

    One row, ``compass``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Compass")

    def build(self) -> None:
        self.add(
            ONLY,
            CompassRules(
                coin_monsters=[str(one) for one in self._entry("RANDOlist", 112)],
            ),
        )

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
