"""GuildBonus."""

from __future__ import annotations

from idleonwikibot.models.account.guild_bonuses.guild_bonus import GuildBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import is_placeholder
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class GuildBonusRepo(Repository[GuildBonus]):
    rows = Section(GuildBonus, "GuildBonuses")
    place = Place("Guild Bonuses")
    row_key = "name"

    def is_placeholder(self, key: str, value: GuildBonus) -> bool:
        """A slot with no bonus yet, whatever the developer's note in its name says."""
        return is_placeholder(key) or is_placeholder(str(value.bonus).rpartition("% ")[2])
