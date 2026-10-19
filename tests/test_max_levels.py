"""Max levels the game raises past their default: the rules read from the code, and each source's value."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.misc.max_level_rules import MAX_LEVEL_RULES
from idleonwikibot.repos.published import published
from idleonwikibot.repos.version import Version


@pytest.fixture(scope="module")
def build(extracted: Callable[[str], Version]) -> Source:
    return Source.for_version(extracted("1.23"))


def test_each_rule_is_a_base_and_its_sources_with_their_multipliers(build: Source) -> None:
    rules = build.repo(published(MAX_LEVEL_RULES)).row()
    assert rules is not None
    blessing = rules.rules["Divinity.BlessingMaxLV"]
    assert blessing.base == 100
    assert [(one.block, one.number, one.times) for one in blessing.sources] == [
        ("Thingies", 1, 1), ("Minehead", 9, 1), ("Summoning", 76, 1), ("JellyOperation", 49, 1), ("JellyOperation", 63, 1)]
    assert [one.times for one in rules.rules["GamingStatType.MaxSnailLV"].sources] == [10, 5, 10]


def test_a_source_with_no_top_leaves_the_blessing_max_open(build: Source) -> None:
    held = max_level(build, "Divinity.BlessingMaxLV")
    assert held["base"] == 100 and held["most"] is None
    by_name = {one["name"]: one for one in held["sources"]}
    assert by_name["Threadhead"]["most"] == 80
    assert (by_name["Big Blessings"]["perLevel"], by_name["Big Blessings"]["mostLevels"]) == (1, 30)
    assert by_name["Coral Kid"]["mostLevels"] is None
    assert by_name["Pointed Prism"]["most"] == by_name["Sharpened Axe"]["most"] == 25


def test_every_source_with_a_top_sums_to_the_most(build: Source) -> None:
    held = max_level(build, "FarmingStuffs.LandRank5thColumnMaxLV")
    assert held["most"] == 1 + 10 + 5 + 30


def test_a_source_the_data_does_not_hold_is_left_out_and_named(build: Source) -> None:
    held = max_level(build, "GamingStatType.MaxSnailLV")
    assert held["unread"] == ["GamingStatType('SuperBitType', 40)"]
    assert held["most"] == 25 + 10 + 5
