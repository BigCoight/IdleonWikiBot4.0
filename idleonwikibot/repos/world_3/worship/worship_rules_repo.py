"""Worship's loose constants: what each prayer slot needs."""

from __future__ import annotations

from idleonwikibot.models.world_3.worship.worship_rules import WorshipRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rules_repository import RulesRepository
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The one row.
ONLY = "worship"


class WorshipRulesRepo(RulesRepository[WorshipRules]):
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


#: What the game writes for a level nothing reaches.
UNREACHABLE = {"999", "9999"}


def _reachable(value: str) -> float | None:
    """A level, or ``None`` for the game's unreachable sentinel."""
    return None if str(value) in UNREACHABLE else float(value)
