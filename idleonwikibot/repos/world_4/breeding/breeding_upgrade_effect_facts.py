"""What Breeding's upgrades do per level, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_4.breeding.breeding_upgrades import BREEDING_UPGRADES
from idleonwikibot.models.world_4.breeding.breeding_upgrade_effect import (
    BreedingUpgradeEffect,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BreedingUpgradeEffectFacts(Repository[BreedingUpgradeEffect]):
    """Every Breeding upgrade's bonus formula and unlock level, keyed by the
    upgrade's index in `BreedingUpgradeRepo`, from the ``breeding_upgrades``
    code fact.

    Upgrade ``n`` sits in the screen's slot ``n - 1`` and opens at Breeding
    level ``step * (n - 1) + late_step * max(0, n - 1 - late_from)``; upgrade 0
    (no upgrade selected) and the first slot are open from level 1.

    A build extracted before the fact existed holds nothing here.
    """
    place = Place("Breeding")

    def build(self) -> None:
        found = self.fact(BREEDING_UPGRADES)
        if found is None:
            return
        for index, bonus in sorted(found.bonuses.items(), key=lambda pair: int(pair[0])):
            number = int(index)
            slot = number - 1
            level = 0 if slot < 0 else found.step * slot + found.late_step * max(0, slot - found.late_from)
            try:
                row = BreedingUpgradeEffect(
                    kind=bonus.kind,
                    scale=bonus.scale,
                    power=bonus.power,
                    achievement=bonus.achievement,
                    step=bonus.step,
                    most=bonus.most,
                    index=number,
                    unlock_level=max(1, level),
                    minehead_max=number in found.max_raised,
                )
            except ValueError as error:
                self.version.problem(f"{BREEDING_UPGRADES.name} upgrade {index}: {error}")
                continue
            self.add(index, row)
