"""The Steam achievements, and how they map onto the game's own."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, ShippedName


class SteamAchievement(Model):
    """One Steam achievement, and which of the game's own it unlocks from.

    `AchSteam2Reg` is a flat list: its *n*th entry is the index of the in-game
    achievement that grants Steam achievement *n*. 130 of the game's 420
    achievements have a Steam counterpart.
    """

    steam_index: Count
    #: The in-game achievement's position in `AchievementRepo`'s ordered view.
    achievement_index: Count
    #: That achievement's name, so the row reads without a second lookup.
    display_name: ShippedName = None

    class Meta:
        match_on = "steam_index"

    def render(self) -> str:
        return f"Steam {self.steam_index} -> {self.display_name or self.achievement_index}"


class SteamAchievementReward(Model):
    """One row of `SteamAchieves`.

    Sixty-one rows of four numbers, none of them named anywhere and none of them
    the same length as the Steam mapping beside it, so the two are not joined.
    All four columns are asked about.
    """

    index: Count
    x1: Count = at(0)
    x2: Count = at(1)
    x3: Count = at(2)
    x4: Count = at(3)

    class Meta:
        width = 4
        match_on = "index"

    def render(self) -> str:
        return f"{self.index}: {self.x1}, {self.x2}, {self.x3}, {self.x4}"
