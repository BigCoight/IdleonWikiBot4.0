"""What Breeding's upgrades do per level, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world4.breeding_upgrade_effect import BreedingUpgradeEffect
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: What the record is filed under inside the section.
FACT = "breeding_upgrades"


class BreedingUpgradeEffectRepo(Repository[BreedingUpgradeEffect]):
    """Every Breeding upgrade's bonus formula and unlock level, keyed by the
    upgrade's index in `BreedingUpgradeRepo`, from the ``breeding_upgrades``
    code fact.

    Upgrade ``n`` sits in the screen's slot ``n - 1`` and opens at Breeding
    level ``step * (n - 1) + late_step * max(0, n - 1 - late_from)``; upgrade 0
    (no upgrade selected) and the first slot are open from level 1.

    A build extracted before the fact existed holds nothing here.
    """

    sections = (FACTS,)
    category = "Worlds/4"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for index, bonus in sorted(found["bonuses"].items(), key=lambda pair: int(pair[0])):
            number = int(index)
            slot = number - 1
            level = 0 if slot < 0 else found["step"] * slot + found["late_step"] * max(0, slot - found["late_from"])
            try:
                row = BreedingUpgradeEffect(index=number, unlock_level=max(1, level),
                                            minehead_max=number in found["max_raised"], **bonus)
            except ValueError as error:
                self.version.problem(f"{FACT} upgrade {index}: {error}")
                continue
            self.add(index, row)
