"""One of the Caverns' monuments, with everything it unlocks and rewards."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.models.world_5.the_caverns.monuments.monument_reward import (
    MonumentReward,
)
from idleonwikibot.models.world_5.the_caverns.monuments.monument_unlock import (
    MonumentUnlock,
)


class Monument(Model):
    """A monument: its name, the eight bonuses its hours unlock and its rewards.

    The unlocks and rewards are the rows `MonumentUnlockRepo` and
    `MonumentRewardRepo` hold, grouped by the monument they carry, not read a
    second time.
    """

    #: Which monument, from 0: 0 Bravery, 1 Justice, 2 Wisdom (`HolesInfo[41]`).
    index: Count
    #: `HolesInfo[41][index]`, or `None` past the end of that list.
    name: DisplayText | None
    unlocks: list[MonumentUnlock]
    rewards: list[MonumentReward]

    class Meta:
        match_on = "index"
        title = "name"
        hide = ("index",)

    def render(self) -> str:
        return f"Monument {self.index}: {self.name}"
