"""The Refinery's loose constants: power caps."""

from __future__ import annotations

from idleonwikibot.models.world3.refinery_rules import RefineryRules
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.rules_repository import RulesRepository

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
