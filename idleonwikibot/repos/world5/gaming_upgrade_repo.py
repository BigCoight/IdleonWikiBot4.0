"""GamingUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_upgrade import GamingUpgrade
from idleonwikibot.repos.base import Repository


class GamingUpgradeRepo(Repository[GamingUpgrade]):
    sections = ("GamingUpgrades",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GamingUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GamingUpgrades row {index}: {error}")
                continue
            self.add(str(row.name), row)
