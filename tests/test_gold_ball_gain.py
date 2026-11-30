"""Gold Ball Gain: a pachinko hole's Gold Balls, read from the Arcade screen's own code."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.facts.plumbing.bonus_index.screen_formulas import (
    SCREEN_FORMULAS,
    SITES,
)
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_lists import stat_names

GOLD_BALLS = "GoldBallGain"


def test_the_stats_are_named() -> None:
    names = stat_names()
    assert names[f"Screen.{GOLD_BALLS}"] == "Gold Ball Gain"
    assert names["CookingR.CookingUpgSpiceCostQty"] == "Kitchen Cost Reduction"
    assert GOLD_BALLS in SITES


def test_the_grant_reads_the_slime_and_the_extra_percent(newest: Callable[[], Version]) -> None:
    loader = Loader(newest())
    held = loader.get(StatBonusRepo).fact(SCREEN_FORMULAS)
    rule = f"Screen.{GOLD_BALLS}"
    assert held is None or rule not in held.refused, f"the pachinko code no longer matches: {held.refused[rule] if held else ''}"
    if held is None or GOLD_BALLS not in held.blocks["Screen"]:
        pytest.skip("the newest build's facts do not hold the site yet (extract --facts-only)")
    grants = loader.get(StatBonusRepo).by_key[rule].grants
    assert any(one.repository == "CompanionRepo" and one.via == "" for one in grants)
    assert any(one.via == "Summoning.ArcadeGballsExtraPCT" for one in grants)
    # The extra percent is one `1 + sum / 100` factor of the grant: its summed rows are one percent group.
    summed = [one for one in grants if one.via == "Summoning.ArcadeGballsExtraPCT" and one.stacks != ["multiplier"]]
    assert summed and {tuple(one.stacks) for one in summed} == {("percent group",)}
    assert len({one.group for one in summed}) == 1
