"""PetUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world4.breeding_upgrade import BreedingUpgrade
from idleonwikibot.repos.base import Repository


class BreedingUpgradeRepo(Repository[BreedingUpgrade]):
    sections = ("PetUpgradeINFO",)
    category = "Worlds/4"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = BreedingUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"PetUpgradeINFO row {index}: {error}")
                continue
            self.add(str(row.upgrade_name), row)
