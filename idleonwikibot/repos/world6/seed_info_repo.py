"""SeedInfo."""

from __future__ import annotations

from idleonwikibot.models.world6.seed_info import SeedInfo
from idleonwikibot.repos.base import Repository


class SeedInfoRepo(Repository[SeedInfo]):
    sections = ("SeedInfo",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SeedInfo.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SeedInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
