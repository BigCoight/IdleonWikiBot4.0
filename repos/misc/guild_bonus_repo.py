"""GuildBonus."""

from __future__ import annotations

from models.misc.guild_bonus import GuildBonus
from repos.base import Repository


class GuildBonusRepo(Repository[GuildBonus]):
    sections = ("GuildBonuses",)
    category = "Misc"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GuildBonus.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GuildBonuses row {index}: {error}")
                continue
            self.add(str(row.name), row)
