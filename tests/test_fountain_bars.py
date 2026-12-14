"""The Fountain's upgrade-added bars: each names a Fountain upgrade, and needs and fills by a positive amount."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_bar_repo import (
    FountainBarFills,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo import (
    FountainUpgradeRepo,
)


def test_each_bar_names_an_upgrade_and_fills(newest: Callable[[], Version]) -> None:
    build = newest()
    upgrades = FountainUpgradeRepo.load(build)
    for key, bar in FountainBarFills.load(build).items():
        assert f"{bar.water}:{bar.index}" in upgrades.by_key, key
        assert bar.needs is not None and bar.needs > 0, key
        assert bar.per_second is not None and bar.per_second > 0, key
