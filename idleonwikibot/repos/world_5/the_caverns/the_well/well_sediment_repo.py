"""The Well's sediments."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import whole_of
from idleonwikibot.models.world_5.the_caverns.the_well.well_sediment import WellSediment
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: The rock to clear before each sediment opens (``SedimentMax`` reads it too).
ROCKS = section_index("HolesInfo", "SedimentMax")


class WellSedimentRepo(Repository[WellSediment]):
    """`HolesInfo[21]`, keyed by the sediment's position."""

    sections = (SECTION,)
    place = Place("The Caverns", "The Well")

    def build(self) -> None:
        found = entries(self, ROCKS)
        if found is None:
            return
        for index, rocks in enumerate(found[0]):
            try:
                sediment = WellSediment(index=index, rocks_to_clear=whole_of(rocks))
            except ValueError as error:
                self.version.problem(f"HolesInfo[{ROCKS}][{index}]: {error}")
                continue
            self.add(str(index), sediment)
