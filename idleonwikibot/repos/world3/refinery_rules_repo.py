"""The Refinery's loose constants: power caps."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world3.refinery_rules import RefineryRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "refinery"


class RefineryRulesRepo(Repository[RefineryRules]):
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

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
