"""The rewards a monument run can give."""

from __future__ import annotations

from idleonwikibot.core.text import nth
from idleonwikibot.models._core.plain_values import number_of
from idleonwikibot.models.world_5.the_caverns.monuments.monument_reward import (
    MonumentReward,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import (
    MONUMENT_NAMES,
    SECTION,
    entries,
)

#: The rewards, ten per monument, and the number each one's bonus uses.
REWARDS, VALUES = section_indexes("HolesInfo", "MonumentRewards", "MonumentROGbonuses")
EACH = section_column(10)


class MonumentRewardRepo(Repository[MonumentReward]):
    """The `HolesInfo` lists `MonumentRewards` and `MonumentROGbonuses` read at the same position, keyed ``monument:position``.

    The rewards fix the rows. Values past the last reward belong to no reward
    and are not rows -- the value list runs on through the placeholder
    monuments' blocks further than the texts do. A reward with no value is
    reported and left out rather than published with none.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Monuments")

    def build(self) -> None:
        found = entries(self, REWARDS, VALUES, MONUMENT_NAMES)
        if found is None:
            return
        rewards, values, names = found
        for spot, text in enumerate(rewards):
            monument, position = divmod(spot, EACH)
            try:
                reward = MonumentReward(
                    monument=monument,
                    monument_name=nth(names, monument),
                    position=position,
                    description=text,
                    value=number_of(values[spot]),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"{SECTION}[{REWARDS}][{spot}]: {error}")
                continue
            self.add(f"{monument}:{position}", reward)
