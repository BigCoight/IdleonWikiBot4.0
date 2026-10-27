"""GamingUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_5.gaming.gaming_fertilizer.gaming_upgrade import (
    GamingUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class GamingUpgradeRepo(Repository[GamingUpgrade]):
    sections = ("GamingUpgrades",)
    place = Place("Gaming", "Gaming Fertilizer")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GamingUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GamingUpgrades row {index}: {error}")
                continue
            self.add(str(row.name), row)
