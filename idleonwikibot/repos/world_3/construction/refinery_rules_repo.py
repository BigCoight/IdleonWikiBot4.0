"""The Refinery's loose constants: power caps."""

from __future__ import annotations

from idleonwikibot.models.world_3.construction.refinery_rules import RefineryRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rules_repository import RulesRepository
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The one row.
ONLY = "refinery"


class RefineryRulesRepo(RulesRepository[RefineryRules]):
    """The Refinery's loose constants: power caps.

    One row, ``refinery``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Construction")

    def build(self) -> None:
        self.add(
            ONLY,
            RefineryRules(
                power_caps=[float(one) for one in (listed(self, "ref_power_qty_lvl_up") or [])],
            ),
        )
