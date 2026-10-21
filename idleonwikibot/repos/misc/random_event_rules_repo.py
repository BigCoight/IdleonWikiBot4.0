"""Random events' loose constants: the maps they happen on."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.random_event_rules import RandomEventRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "random_events"


class RandomEventRulesRepo(Repository[RandomEventRules]):
    """Random events' loose constants: the maps they happen on.

    One row, ``random_events``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Random Events")

    def build(self) -> None:
        self.add(
            ONLY,
            RandomEventRules(
                world1_maps=[str(one) for one in (listed(self, "killroy_rooms_w1") or [])],
                world2_maps=[str(one) for one in (listed(self, "killroy_rooms_w2") or [])],
                world3_maps=[str(one) for one in (listed(self, "killroy_rooms_w3") or [])],
                world4_maps=[str(one) for one in (listed(self, "killroy_rooms_w4") or [])],
                world5_maps=[str(one) for one in (listed(self, "killroy_rooms_w5") or [])],
                world6_maps=[str(one) for one in (listed(self, "killroy_rooms_w6") or [])],
            ),
        )

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
