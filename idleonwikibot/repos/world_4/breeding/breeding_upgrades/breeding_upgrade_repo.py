"""PetUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_4.breeding.breeding_upgrades.breeding_upgrade import (
    BreedingUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class BreedingUpgradeRepo(Repository[BreedingUpgrade]):
    rows = Section(BreedingUpgrade, "PetUpgradeINFO")
    place = Place("Breeding", "Breeding Upgrades")

    def build(self) -> None:
        for row in self.rows.values():
            self.add(str(row.upgrade_name), row)
