"""What the guild bonus screen writes in each bonus's text, from the screen's code."""

from __future__ import annotations

from idleonwikibot.models.misc.guild_bonus_screen import GuildBonusScreen
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.guild_bonus_repo import GuildBonusRepo

FACT = "guild_bonus_screen"


class GuildBonusScreenRepo(Repository[GuildBonusScreen]):
    """One row per guild bonus, keyed by its place in the game's list.

    Read from ``_customblocks.guild_bonus_screen``
    (`core.extract.guild_bonus_screen`): the second line of a cut text, and the
    numbers the screen's ``}`` and ``]`` fills start from, set only on a bonus
    whose text has that mark.
    """

    sections = (FACTS, "GuildBonuses")
    category = "Misc"

    bonuses: GuildBonusRepo

    def build(self) -> None:
        screen = code_fact(self, FACT)
        if screen is None:
            return
        for index, one in enumerate(self.bonuses.as_list):
            text = str(one.bonus)
            self.add(str(index), GuildBonusScreen(
                index=index,
                continued=screen["continued"].get(str(index)),
                inverse_of=screen["inverseOf"] if "}" in text else None,
                members_from=screen["membersFrom"] if "]" in text else None,
            ))
