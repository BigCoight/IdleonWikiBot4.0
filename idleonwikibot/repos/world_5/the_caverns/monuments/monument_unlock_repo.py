"""The bonuses each monument unlocks by hours."""

from __future__ import annotations

from idleonwikibot.core.text import nth
from idleonwikibot.models._core.plain_values import whole_or_none
from idleonwikibot.models.world_5.the_caverns.monuments.monument_unlock import (
    MonumentUnlock,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import (
    MONUMENT_NAMES,
    SECTION,
    entries,
)

#: The hours at which each of a monument's bonuses unlocks, shared by all.
HOURS = section_index("HolesInfo", "MonumentUnlockHours")
#: The bonuses, eight per monument.
BONUSES = section_index("HolesInfo", "MonumentUnlockBonuses")
EACH = section_column(8)


class MonumentUnlockRepo(Repository[MonumentUnlock]):
    """The `HolesInfo` lists `MonumentUnlockHours` and `MonumentUnlockBonuses`, keyed ``monument:position``.

    Every bonus the list holds is a row, the placeholder monuments past Wisdom
    (``Monument_4`` onwards) included: they are the game's, and a page shows
    the monuments it has.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Monuments")

    def build(self) -> None:
        found = entries(self, HOURS, BONUSES, MONUMENT_NAMES)
        if found is None:
            return
        hours, bonuses, names = found
        for spot, text in enumerate(bonuses):
            monument, position = divmod(spot, EACH)
            try:
                unlock = MonumentUnlock(
                    monument=monument,
                    monument_name=nth(names, monument),
                    position=position,
                    hours_required=whole_or_none(nth(hours, position)),
                    description=text,
                )
            except ValueError as error:
                self.version.problem(f"{SECTION}[{BONUSES}][{spot}]: {error}")
                continue
            self.add(f"{monument}:{position}", unlock)
