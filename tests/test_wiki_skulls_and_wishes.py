"""The Rift's Celestial Skulls and the Glimmerwick Candle's wish chances, on their cut."""

from __future__ import annotations

from idleonwikibot.core.wiki.calculator import one_in_at
from idleonwikibot.core.wiki.rule_pricing import written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.tome.tome_wish_repos import TomeTierWishes
from idleonwikibot.repos.world_4.rift.celestial_skull_repos import (
    CelestialSkullCalculatorRepo,
    CelestialSkullTaskRepo,
)
from idleonwikibot.subjects.world_4.rift.the_rift import SkullRow


def test_each_skull_is_a_deathnote_monster_with_its_tasks(cut_build: Version) -> None:
    build = cut_build
    skulls = Loader.for_version(build).get(CelestialSkullTaskRepo).as_list
    first, second, eleventh = skulls[0], skulls[1], skulls[10]
    # The first skull is the Deathnote's first monster, asked of an account with none claimed.
    assert (first.number, first.claimed, first.name) == (1, 0, "Green Mushroom")
    # Celestial_KillsREQ: 1e12 * 1.2^claimed.
    assert (first.kills, second.kills) == (1e12, 1.2e12)
    # Celestial_SkullsReq: round(1 + claimed + 2 * floor(claimed / 10)).
    assert (first.crystal_skulls, second.crystal_skulls, eleventh.crystal_skulls) == (1, 2, 13)
    # Celestial_SkullDR: (10000 + min(30000, 5000 * claimed)) * 1.15^claimed, one in which drops.
    assert first.drop_odds == 10000
    assert SkullRow.of(first, Source.for_version(build)).drop_chance == 1e-4
    assert round(second.drop_odds or 0) == 17250


def test_the_skull_calculator_writes_each_rule_in_the_skulls_claimed(cut_build: Version) -> None:
    build = cut_build
    (formulas,) = Loader.for_version(build).get(CelestialSkullCalculatorRepo).as_list
    source = Source.for_version(build)
    assert written_formula(formulas.kills, source) == "1000000000000 * pow(1.2, skullsClaimed)"
    assert "floor(skullsClaimed / 10)" in written_formula(formulas.crystal_skulls, source)
    # A kill rolls a Crystal Skull below Drop Rarity * (1 / Celestial_SkullDR).
    assert formulas.rolled_by == "Drop_Rarity"
    assert one_in_at("skullOdds", "dropRarity") == "max(1, skullOdds / dropRarity)"


def test_each_tome_tier_has_the_candles_chance(cut_build: Version) -> None:
    wishes = {one.name: one.chance or 0 for one in Loader.for_version(cut_build).get(TomeTierWishes).as_list}
    # TomeWish_chance: 1 in 30 at the top 0.1%, 1 in 50 at the top 1%, 1 in 90 at the top 50%.
    assert (round(1 / wishes["0.1%"]), round(1 / wishes["1%"]), round(1 / wishes["50%"])) == (30, 50, 90)
    # An account in no tier: the rule's last arm, 1 in 120.
    assert round(1 / wishes[None]) == 120
