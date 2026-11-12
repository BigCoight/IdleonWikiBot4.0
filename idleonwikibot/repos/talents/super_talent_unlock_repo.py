"""The Royal Armory upgrade the super talent unlock reads, by the ``super_talent_unlock`` fact."""

from __future__ import annotations

from idleonwikibot.facts.talents.super_talent_unlock import SUPER_TALENT_UNLOCK
from idleonwikibot.models.talents.super_talent_unlock import SuperTalentUnlock
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_6.royal_armory.armory_upgrade_repo import ArmoryUpgradeRepo


class SuperTalentUnlockRepo(Repository[SuperTalentUnlock]):
    """One row, keyed by the upgrade's name. **An upgrade past ``ArmoryUpg`` is a problem.**"""

    place = Place("Talents")

    upgrades: ArmoryUpgradeRepo

    def build(self) -> None:
        found = self.fact(SUPER_TALENT_UNLOCK)
        if found is None:
            return
        rows = self.upgrades.as_list
        if not 0 <= found.upgrade < len(rows):
            self.version.problem(f"{SUPER_TALENT_UNLOCK.name}: upgrade {found.upgrade} is past ArmoryUpg's {len(rows)} rows")
            return
        name = str(rows[found.upgrade].name)
        self.add(name, SuperTalentUnlock(upgrade=found.upgrade, upgrade_name=name, level=found.level))
