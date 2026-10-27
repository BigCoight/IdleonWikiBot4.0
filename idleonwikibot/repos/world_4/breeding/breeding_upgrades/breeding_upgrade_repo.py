"""PetUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_4.breeding.breeding_upgrades.breeding_upgrade import (
    BreedingUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BreedingUpgradeRepo(Repository[BreedingUpgrade]):
    sections = ("PetUpgradeINFO",)
    place = Place("Breeding", "Breeding Upgrades")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = BreedingUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"PetUpgradeINFO row {index}: {error}")
                continue
            self.add(str(row.upgrade_name), row)
