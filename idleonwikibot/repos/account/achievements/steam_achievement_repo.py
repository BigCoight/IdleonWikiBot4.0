"""The Steam achievements."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Wholes
from idleonwikibot.models.account.achievements.steam_achievement import SteamAchievement
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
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

    entries = Section(Wholes, "AchSteam2Reg", one=True)
    place = Place("Achievements")

    achievements: AchievementRepo

    def build(self) -> None:
        known = self.achievements.as_list
        for steam, which in enumerate(self.entries.values):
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
                    display_name=known[which].name,
                ),
            )
