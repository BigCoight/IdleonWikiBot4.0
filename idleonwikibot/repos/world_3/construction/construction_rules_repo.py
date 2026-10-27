"""Construction's loose constants: the cog shelves and cog costs."""

from __future__ import annotations

from idleonwikibot.models.world_3.construction.construction_rules import ConstructionRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rules_repository import RulesRepository
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The one row.
ONLY = "construction"


class ConstructionRulesRepo(RulesRepository[ConstructionRules]):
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
