"""What the guild bonus screen writes in each bonus's text, from the screen's code."""

from __future__ import annotations

from idleonwikibot.facts.account.guild_bonuses.guild_bonus_screen import (
    GUILD_BONUS_SCREEN,
)
from idleonwikibot.models.account.guild_bonuses.guild_bonus_screen import GuildBonusScreen
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.guild_bonuses.guild_bonus_repo import GuildBonusRepo


class GuildBonusScreenRepo(Repository[GuildBonusScreen]):
    """One row per guild bonus, keyed by its place in the game's list.

    Read from ``_customblocks.guild_bonus_screen``
    (`facts.account.guild_bonuses.guild_bonus_screen`): the second line of a cut text, and the
    numbers the screen's ``}`` and ``]`` fills start from, set only on a bonus
    whose text has that mark.
    """

    sections = ("GuildBonuses",)
    place = Place("Guild Bonuses", plumbing=True)

    bonuses: GuildBonusRepo

    def build(self) -> None:
        screen = self.fact(GUILD_BONUS_SCREEN)
        if screen is None:
            return
        for index, one in enumerate(self.bonuses.as_list):
            text = str(one.bonus)
            self.add(str(index), GuildBonusScreen(
                index=index,
                continued=screen.continued.get(str(index)),
                inverse_of=screen.inverse_of if "}" in text else None,
                members_from=screen.members_from if "]" in text else None,
            ))
