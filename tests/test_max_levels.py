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


def test_two_bits_with_one_description_are_both_read(build: Source) -> None:
    # Snail Genesis (29) and Snail Zenith (40) share their description; a bit is its number.
    held = max_level(build, "GamingStatType.MaxSnailLV")
    assert [one["name"] for one in held["sources"]] == ["Snail Genesis", "Snail Omega", "Snail Zenith"]
    assert held["most"] == 25 + 10 + 5 + 10
    assert held["sources"][2]["system"] == "Gaming Superbits (Duperbits)"


def test_a_menagerie_unlock_raises_one_coral_and_the_shiny_level(build: Source) -> None:
    coral = max_level(build, "CoralReef.MaxLevel")
    assert (coral["base"], coral["most"], coral["row"]) == (12, 15, 3)
    assert max_level(build, "Breeding.ShinyLevel")["most"] == 30


def test_an_artifact_counts_at_its_last_tier_and_a_capped_source_at_its_cap(build: Source) -> None:
    meal = max_level(build, "CookingR.CookingMealMaxLVlol")
    by_name = {one["name"]: one for one in meal["sources"]}
    assert by_name["Causticolumn"]["most"] == 70
    assert by_name["Supreme Head Chef Status"]["most"] == 20
    assert meal["most"] == 180


def test_a_menagerie_boost_leaves_the_atoms_open(build: Source) -> None:
    assert max_level(build, "AtomCollider.AtomMaxLv")["most"] is None


def test_the_vault_rule_and_each_tower_base_are_read(build: Source) -> None:
    rules = build.repo(published(MAX_LEVEL_RULES)).row()
    assert rules is not None and rules.vault is not None
    assert (rules.vault.grid, rules.vault.shop, rules.vault.bundle, rules.vault.bundle_adds, rules.vault.least) == (
        169, 40, "bon_u", 10, 2)
    assert {one.base: [source.get("adds") for source in one.sources if "mastery" in source] for one in rules.towers} == {
        50: [30], 101: [100], 15: [35], 100: [100]}


def test_the_exotic_limit_is_its_base_and_every_named_source(build: Source) -> None:
    held = max_level(build, "FarmingStuffs.ExoticPurchasesAllowed")
    assert held["base"] > 0 and held["sources"] and "unread" not in held
    assert all(one["name"] and one["most"] is not None for one in held["sources"])
    assert held["most"] == held["base"] + sum(one["most"] for one in held["sources"])
    # A source the code multiplies adds that many times what it gives.
    assert any(one["times"] > 1 and one["most"] == one["times"] for one in held["sources"])


def test_a_gambit_bonus_that_grows_with_points_has_no_top(build: Source) -> None:
    held = max_level(build, "Holes2.Gambit_SummoningDoublersLeft")
    grows = [one for one in held["sources"] if one.get("grows")]
    assert grows and all(one["most"] is None for one in grows)
    assert held["most"] is None
    assert any(one["system"] == "Event Shop" and one["most"] == one["times"] for one in held["sources"])
