"""GuildBonus."""

from __future__ import annotations

from idleonwikibot.models.account.guild_bonuses.guild_bonus import GuildBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class GuildBonusRepo(Repository[GuildBonus]):
    sections = ("GuildBonuses",)
    place = Place("Guild Bonuses")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GuildBonus.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GuildBonuses row {index}: {error}")
                continue
            self.add(str(row.name), row)
