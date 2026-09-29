"""SummonUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world6.summoning_upgrade import SummoningUpgrade
from idleonwikibot.repos.base import Repository


class SummoningUpgradeRepo(Repository[SummoningUpgrade]):
    sections = ("SummonUPG",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SummoningUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SummonUPG row {index}: {error}")
                continue
            self.add(str(row.name), row)
