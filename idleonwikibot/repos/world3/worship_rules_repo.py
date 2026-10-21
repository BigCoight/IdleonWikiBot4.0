"""Worship's loose constants: what each prayer slot needs."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world3.worship_rules import WorshipRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "worship"


class WorshipRulesRepo(Repository[WorshipRules]):
    """Worship's loose constants: what each prayer slot needs.

    One row, ``worship``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Worship")

    def build(self) -> None:
        self.add(
            ONLY,
            WorshipRules(
                prayer_slot_levels=[_reachable(one) for one in (listed(self, "wizard_lv_prayer_slot") or [])],
            ),
        )

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])


#: What the game writes for a level nothing reaches.
UNREACHABLE = {"999", "9999"}


def _reachable(value: str) -> float | None:
    """A level, or ``None`` for the game's unreachable sentinel."""
    return None if str(value) in UNREACHABLE else float(value)
