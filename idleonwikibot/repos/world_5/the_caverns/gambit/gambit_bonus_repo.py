"""The Gambit's bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import flag_of, number_of
from idleonwikibot.models.world_5.the_caverns.gambit.gambit_bonus import GambitBonus
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.overrides.constants.world_5.the_caverns import (
    GAMBIT_BONUS_FIELDS,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

BONUSES = section_index("HolesInfo", "GambitBonuses")

#: A bonus's four ``|``-separated fields.
VALUE = section_column(0)
GROWS = section_column(1)
NOTE = section_column(2)
DESCRIPTION = section_column(3)

#: What the game writes in the note field of a bonus that has no note.
NO_NOTE = "no"


class GambitBonusRepo(Repository[GambitBonus]):
    """`HolesInfo[71]`, keyed by the bonus's position.

    A bonus of any other width than four fields is reported and left out, for
    the reason `JusticeCaseRepo` gives. The flag a choosable bonus's description
    carries is read into ``choosable`` and kept out of the description; a build
    where no bonus carries it is reported.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Gambit")

    def build(self) -> None:
        found = entries(self, BONUSES)
        if found is None:
            return
        for index, raw in enumerate(found[0]):
            fields = str(raw).split("|")
            if len(fields) != GAMBIT_BONUS_FIELDS:
                self.version.problem(
                    f"HolesInfo[{BONUSES}][{index}] has {len(fields)} fields, not "
                    f"{GAMBIT_BONUS_FIELDS}"
                )
                continue
            try:
                bonus = GambitBonus(
                    index=index,
                    value=number_of(fields[VALUE]),
                    grows_with_points=flag_of(fields[GROWS]),
                    note=None if fields[NOTE] == NO_NOTE else fields[NOTE],
                    description=fields[DESCRIPTION],
                    choosable=GambitBonus.flagged(fields[DESCRIPTION]),
                )
            except ValueError as error:
                self.version.problem(f"HolesInfo[{BONUSES}][{index}]: {error}")
                continue
            self.add(str(index), bonus)
        if not any(one.choosable for one in self.as_list):
            self.version.problem(f"{SECTION} entry {BONUSES}: no Gambit bonus carries the choosable flag")
