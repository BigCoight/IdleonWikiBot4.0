"""Random events' loose constants: the maps they happen on."""

from __future__ import annotations

from idleonwikibot.models.general.random_events.random_event_rules import RandomEventRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rules_repository import RulesRepository
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The one row.
ONLY = "random_events"


class RandomEventRulesRepo(RulesRepository[RandomEventRules]):
    """Random events' loose constants: the maps they happen on.

    One row, ``random_events``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Random Events", plumbing=True)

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
