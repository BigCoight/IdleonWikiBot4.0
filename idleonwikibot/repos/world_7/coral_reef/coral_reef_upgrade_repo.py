"""CoralReefUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_7.coral_reef.coral_reef_upgrade import CoralReefUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CoralReefUpgradeRepo(Repository[CoralReefUpgrade]):
    sections = ("CoralReef",)
    place = Place("Coral Reef")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = CoralReefUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"CoralReef row {index}: {error}")
                continue
            self.add(f"{index}", row)
