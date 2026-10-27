"""The Steam achievements, and how they map onto the game's own."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, ShippedName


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
        hide = ("achievement_index", "steam_index")

    def render(self) -> str:
        return f"Steam {self.steam_index} -> {self.display_name or self.achievement_index}"


class SteamAchievementReward(Model):
    """One row of `SteamAchieves`: what a Steam achievement asks and pays.

    Sixty-one rows of four numbers, read by the game where it marks a Steam
    achievement done and drops its reward. The table is not the same length as
    the Steam mapping beside it, so the two are not joined.
    """

    index: Count
    #: Progress at which the Steam achievement is marked done.
    requirement: Count = at(0)
    #: Gems dropped when it is done.
    gem_drops: Count = at(1)
    #: Time candies dropped when it is done.
    time_candy_drops: Count = at(2)
    #: Which time candy drops: the item is `Timecandy{this}`.
    time_candy_tier: Count = at(3)

    class Meta:
        width = 4
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return (
            f"{self.index}: {self.requirement}, {self.gem_drops}, "
            f"{self.time_candy_drops}, {self.time_candy_tier}"
        )
