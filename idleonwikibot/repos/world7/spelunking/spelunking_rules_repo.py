"""Spelunking's loose constants: character slots and run bonuses."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world7.spelunking.spelunking_rules import SpelunkingRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "spelunking"


class SpelunkingRulesRepo(Repository[SpelunkingRules]):
    """Spelunking's loose constants: character slots and run bonuses.

    One row, ``spelunking``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("Spelunky",)
    place = Place("Spelunking")

    def build(self) -> None:
        self.add(
            ONLY,
            SpelunkingRules(
                character_slots=[int(float(one)) for one in self._entry("Spelunky", 0)],
                run_bonus_texts=list(self._entry("Spelunky", 2)),
            ),
        )

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
