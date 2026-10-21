"""The Jade Emporium's loose constants: the golden foods its bonus covers."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world6.jade_emporium_rules import JadeEmporiumRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "jade_emporium"


class JadeEmporiumRulesRepo(Repository[JadeEmporiumRules]):
    """The Jade Emporium's loose constants: the golden foods its bonus covers.

    One row, ``jade_emporium``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("NinjaInfo",)
    place = Place("Sneaking", "Jade Emporium")

    def build(self) -> None:
        self.add(
            ONLY,
            JadeEmporiumRules(
                golden_foods=[str(one) for one in self._entry("NinjaInfo", 29)[2::3]],
            ),
        )

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
