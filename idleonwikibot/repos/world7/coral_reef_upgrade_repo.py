"""CoralReefUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world7.coral_reef_upgrade import CoralReefUpgrade
from idleonwikibot.repos.base import Repository


class CoralReefUpgradeRepo(Repository[CoralReefUpgrade]):
    sections = ("CoralReef",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = CoralReefUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"CoralReef row {index}: {error}")
                continue
            self.add(f"{index}", row)
