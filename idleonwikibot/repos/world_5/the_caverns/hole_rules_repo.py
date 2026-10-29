"""The Caverns' loose constants: villagers, cavern titles and the Motherlode's kinds."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.hole_rules import HoleRules
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import entries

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
        held: dict[str, list[str]] = {
            "villager_descriptions": self._entry("HolesInfo", "VillagerDescriptions"),
            "cavern_titles": self._entry("HolesInfo", "CavernTitles"),
            "motherlode_efficiencies": self._entry("HolesInfo", "MotherlodeEfficiencies"),
            "motherlode_drops": self._entry("HolesInfo", "MotherlodeDrops"),
            "motherlode_layers": self._entry("HolesInfo", "MotherlodeLayers"),
        }
        self.add(ONLY, HoleRules.model_validate(held))


    def _entry(self, section: str, name: str) -> list[str]:
        """The entry of ``section`` named ``name``, or empty with a problem recorded."""
        found = entries(self, section_index(section, name))
        return list(found[0]) if found is not None else []

