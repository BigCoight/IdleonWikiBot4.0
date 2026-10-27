"""The Caverns' loose constants: villagers, cavern titles and the Motherlode's kinds."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world_5.the_caverns.hole_rules import HoleRules
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The one row.
ONLY = "hole"


class HoleRulesRepo(Repository[HoleRules]):
    """The Caverns' loose constants: villagers, cavern titles and the Motherlode's kinds.

    One row, ``hole``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("HolesInfo",)
    place = Place("The Caverns")

    def build(self) -> None:
        self.add(
            ONLY,
            HoleRules(
                villager_descriptions=list(self._entry("HolesInfo", "VillagerDescriptions")),
                cavern_titles=list(self._entry("HolesInfo", "CavernTitles")),
                motherlode_efficiencies=list(self._entry("HolesInfo", "MotherlodeEfficiencies")),
                motherlode_drops=[str(one) for one in self._entry("HolesInfo", "MotherlodeDrops")],
                motherlode_layers=list(self._entry("HolesInfo", "MotherlodeLayers")),
            ),
        )

    def _entry(self, section: str, name: str) -> list[Any]:
        """The entry of ``section`` named ``name``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        index = section_index(section, name)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
