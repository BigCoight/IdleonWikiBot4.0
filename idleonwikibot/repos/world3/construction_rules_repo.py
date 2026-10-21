"""Construction's loose constants: the cog shelves and cog costs."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world3.construction_rules import ConstructionRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "construction"


class ConstructionRulesRepo(Repository[ConstructionRules]):
    """Construction's loose constants: the cog shelves and cog costs.

    One row, ``construction``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Construction")

    def build(self) -> None:
        self.add(
            ONLY,
            ConstructionRules(
                cog_shelf_levels=[float(one) for one in (listed(self, "cog_lv_req") or [])],
                cog_build_bases=[float(one) for one in (listed(self, "cog_building_req") or [])],
            ),
        )

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
