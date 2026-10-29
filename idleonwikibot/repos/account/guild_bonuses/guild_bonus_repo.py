"""GuildBonus."""

from __future__ import annotations

from idleonwikibot.models.account.guild_bonuses.guild_bonus import GuildBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class GuildBonusRepo(Repository[GuildBonus]):
    rows = Section(GuildBonus, "GuildBonuses")
    place = Place("Guild Bonuses")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
