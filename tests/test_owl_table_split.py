"""``Owlz`` holds Orion's and Poppy's upgrades; each repository takes its own."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_1.orion.orion_feather_repo import OrionFeatherRepo
from idleonwikibot.repos.world_1.orion.orion_upgrade_repo import OrionUpgradeRepo
from idleonwikibot.repos.world_2.poppy.poppy_upgrade_repo import PoppyUpgradeRepo


def test_orion_and_poppy_share_no_upgrade(newest: Callable[[], Version]) -> None:
    version = newest()
    orion = {str(row.name) for row in OrionFeatherRepo.load(version).as_list}
    poppy = {str(row.name) for row in PoppyUpgradeRepo.load(version).as_list}
    assert orion and not orion & poppy
    assert len(orion) == len(OrionUpgradeRepo.load(version).as_list)
