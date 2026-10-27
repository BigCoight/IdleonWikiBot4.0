"""The Steam achievements."""

from __future__ import annotations

from idleonwikibot.models.account.achievements.steam_achievement import SteamAchievement
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.achievements.achievement_repo import AchievementRepo


class SteamAchievementRepo(Repository[SteamAchievement]):
    """`AchSteam2Reg`, keyed by the Steam achievement's number.

    The *n*th entry is the index of the in-game achievement behind Steam
    achievement *n* -- 130 of the game's 420. Nothing had read it.

    The achievement's name is carried, unusually for a link in this project:
    the row is otherwise two bare numbers, and a reader cannot tell whether the
    mapping is right without one of them being readable. It is taken from
    `AchievementRepo` rather than looked up a second way, so the two cannot
    disagree.
    """

    sections = ("AchSteam2Reg",)
    place = Place("Achievements")

    achievements: AchievementRepo

    def build(self) -> None:
        known = self.achievements.as_list
        for steam, raw in enumerate(self.section()):
            try:
                which = int(str(raw))
            except ValueError:
                self.version.problem(
                    f"AchSteam2Reg[{steam}] reads {raw!r}, which is not an "
                    f"achievement index"
                )
                continue
            if not 0 <= which < len(known):
                self.version.problem(
                    f"Steam achievement {steam} points at achievement {which}, "
                    f"which the {len(known)}-row table has not got"
                )
                continue
            self.add(
                str(steam),
                SteamAchievement(
                    steam_index=steam,
                    achievement_index=which,
                    display_name=getattr(known[which], "name", None),
                ),
            )
