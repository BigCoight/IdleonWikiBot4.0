"""CoralReefUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_7.coral_reef.coral_reef_upgrade import CoralReefUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class CoralReefUpgradeRepo(Repository[CoralReefUpgrade]):
    rows = Section(CoralReefUpgrade, "CoralReef")
    place = Place("Coral Reef")

    def build(self) -> None:
        self.add_rows(self.rows)
