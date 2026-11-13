"""Every multiplier the Bits rule reads from a save value, and the sprout's own Bits Per Achievement superbit, is a bonus of the Bits stat."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.facts.world_5.gaming.gaming_bits_rules import GAMING_BITS_RULES
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_5.gaming.gaming_shop_upgrade_repo import (
    GamingShopUpgradeRepo,
)

BITS = "GamingStatType.SproutValueTOTAL"
SHOPS = ("nugget", "palette", "poing", "crowns", "logbook")


def test_each_save_read_multiplier_is_a_row_the_bits_stat_reads(newest: Callable[[], Version]) -> None:
    loader = Loader(newest())
    if loader.get(GamingShopUpgradeRepo).fact(GAMING_BITS_RULES) is None:
        pytest.skip("the newest build's facts do not hold gaming_bits_rules yet (extract --facts-only)")
    rows = {row.shop: row for row in loader.get(GamingShopUpgradeRepo).by_key.values() if row.shop in SHOPS}
    assert set(rows) == set(SHOPS)
    granted = {grant.name for grant in loader.get(StatBonusRepo).by_key[BITS].grants}
    assert {row.name for row in rows.values()} <= granted


def test_bits_per_achievement_is_a_bits_source(newest: Callable[[], Version]) -> None:
    stat = Loader(newest()).get(StatBonusRepo).by_key[BITS]
    assert stat.name == "Gaming Bits"
    assert any(grant.repository == "GamingSuperbit" and grant.term.startswith("GamingStatType('SuperBitType'")
               for grant in stat.grants)
    assert not stat.unresolved
