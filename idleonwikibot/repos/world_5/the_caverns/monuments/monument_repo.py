"""The Caverns' monuments, each with its unlocks and its rewards."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.monuments.monument import Monument
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_reward_repo import (
    MonumentRewardRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_unlock_repo import (
    MonumentUnlockRepo,
)


class MonumentRepo(Repository[Monument]):
    """One row per monument either child names, keyed by its index.

    Beside `MonumentUnlockRepo` and `MonumentRewardRepo`, which keep their own
    rows keyed ``monument:position``; this groups them. A monument appears when
    either list holds a row for it, so the placeholder monuments the game ships
    past Wisdom are here as they are there.
    """

    #: Read through the two children; declared so that a build without the
    #: Caverns is skipped rather than failing inside a dependency.
    sections = (SECTION,)
    place = Place("The Caverns", "Monuments")

    unlocks: MonumentUnlockRepo
    rewards: MonumentRewardRepo

    def build(self) -> None:
        names: dict[int, str | None] = {}
        for unlock in self.unlocks.as_list:
            names.setdefault(int(unlock.monument), unlock.monument_name)
        for reward in self.rewards.as_list:
            names.setdefault(int(reward.monument), reward.monument_name)
        for index in sorted(names):
            self.add(
                str(index),
                Monument(
                    index=index,
                    name=names[index],
                    unlocks=[u for u in self.unlocks.as_list if u.monument == index],
                    rewards=[r for r in self.rewards.as_list if r.monument == index],
                ),
            )
