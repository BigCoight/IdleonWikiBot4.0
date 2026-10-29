"""The numbers beside the Steam achievements."""

from __future__ import annotations

from idleonwikibot.models.account.achievements.steam_achievement import (
    SteamAchievementReward,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class SteamAchievementRewardRepo(Repository[SteamAchievementReward]):
    """`SteamAchieves`, keyed by position.

    Sixty-one rows of four numbers. It sits beside `AchSteam2Reg` and is **not**
    joined to it: that table is 130 long and this is 61, so nothing lines up and
    pretending otherwise would file one achievement's numbers under another.
    All four columns are on the developer question list.
    """

    rows = Section(SteamAchievementReward, "SteamAchieves", position="index")
    place = Place("Achievements")

    def build(self) -> None:
        self.add_rows(self.rows)
