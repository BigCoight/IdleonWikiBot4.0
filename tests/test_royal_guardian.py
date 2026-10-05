"""The Royal Guardian's statues, Orblet Shop, flairs, outposts and Command Rank, on build 1.22.

Expected values are worked by hand from the game's constants, not from the
code under test: a restore is ``1 / [25, 50, 100, 250, ...][n]``; a flair tier
``10 · (n + 1) · 5^tier`` marbles and ``1 + 2 · (300T + 100⌊T/2⌋ + 200⌊T/3⌋)/100``
statue EXP; an Orblet price ``L + base · scale^L``, floored.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.repos.item.birthday_card_repo import BirthdayCardRepo
from idleonwikibot.repos.item.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world7.orblet_glorification_repo import OrbletGlorificationRepo
from idleonwikibot.repos.world7.orblet_market_price_repo import OrbletMarketPriceRepo
from idleonwikibot.repos.world7.outpost_command_rank_repo import OutpostCommandRankRepo
from idleonwikibot.repos.world7.royal_outpost_repo import RoyalOutpostRepo
from idleonwikibot.repos.world7.royal_statue_repo import RoyalStatueRepo


def test_royal_statues_are_named_from_their_pictures_and_priced_by_their_rule(
    extracted: Callable[[str], Version],
) -> None:
    statues = RoyalStatueRepo.load(extracted("1.22")).as_list
    assert [one.name for one in statues[:4]] == [
        "Heracles the Mighty", "Plutus the Prosperous", "Ymir the Frostborne", "Minerva the Resolute",
    ]
    # The placeholders are the game's own rows, marked rather than dropped.
    assert [one.placeholder for one in statues] == [False] * 4 + [True] * 4
    assert [one.restore_chance for one in statues[:4]] == pytest.approx([1 / 25, 1 / 50, 1 / 100, 1 / 250])
    assert [one.restore_item for one in statues[:2]] == ["RGshard0", "RGshard1"]
    # At level 1: 1 / (10 · ceil((25 + 15n²) / 10)).
    assert [one.enchant_chance for one in statues[:4]] == pytest.approx([1 / 30, 1 / 40, 1 / 90, 1 / 160])
    assert statues[0].enchant_item == "RGenh"
    assert statues[0].items_per_try == 1


def test_a_flair_costs_its_statues_marble_and_multiplies_statue_exp(extracted: Callable[[str], Version]) -> None:
    flairs = StatueFlairRepo.load(extracted("1.22"))
    power = flairs.require("0")
    assert power.marble == "RGshard0"
    assert power.unlocked_by == "Statue Flair"
    assert [(tier.cost, tier.exp_multi) for tier in power.tiers] == [(10, 7), (50, 15), (250, 25)]
    # Coral, the last statue: column 4 is 6, Briny Marble.
    coral = flairs.require("31")
    assert coral.marble == "RGshard6"
    assert [tier.cost for tier in coral.tiers] == [320, 1600, 8000]
    assert len(flairs.as_list) == 32


def test_glorification_takes_its_price_at_the_level_it_sets(extracted: Callable[[str], Version]) -> None:
    glory = OrbletGlorificationRepo.load(extracted("1.22")).require("4")
    # The shop shows 25 (level 0); the purchase sets level 1, then takes 1 + 25 · 1.25 = 32.25, floored.
    assert (glory.shown_price, glory.price) == (25, 32)
    assert glory.chance == pytest.approx(0.1)
    assert str(glory.glorified).startswith("This outpost is Glorified!")


def test_orblet_prices_follow_the_shops_rule(extracted: Callable[[str], Version]) -> None:
    prices = OrbletMarketPriceRepo.load(extracted("1.22"))
    # HYDRATION: 3 · 1.08^L + L, floored.
    assert prices.require("HYDRATION").prices[:4] == [3, 4, 5, 6]
    assert len(prices.require("HYDRATION").prices) == 200


def test_outposts_are_the_maps_the_rule_allows(extracted: Callable[[str], Version]) -> None:
    outposts = RoyalOutpostRepo.load(extracted("1.22"))
    assert len(outposts.as_list) == 117
    # Set by RG_KillReq.
    assert outposts.require("6").kills == 8000
    # Spore Meadows by the formula: 3 · (25 + 5 + 21 · 1.3^0.2).
    assert outposts.require("1").kills == pytest.approx(3 * (30 + 21 * 1.3**0.2))
    # Listed by HasOutpost's refusals: 8, 9, every 50th, a screen of another map.
    assert not {"8", "9", "50", "29"} & set(outposts.by_key)


def test_a_command_rank_adds_units_in_the_panels_order(extracted: Callable[[str], Version]) -> None:
    ranks = OutpostCommandRankRepo.load(extracted("1.22")).as_list
    assert [one.adds for one in ranks] == ["Worker", "Trader", "Guard", "Surveyor"] * 2
    assert {one.cycle for one in ranks} == {4}
    assert {one.glorified_adds for one in ranks} == {"Worker"}
    assert {one.upgrade for one in ranks} == {73}


def test_the_birthday_card_drops_a_hat_recipe_or_a_spore_cap(extracted: Callable[[str], Version]) -> None:
    drops = BirthdayCardRepo.load(extracted("1.22")).as_list
    assert [(one.recipe, one.item, one.quantity) for one in drops] == [
        ("EquipmentHats21", "SmithingRecipes1", None), (None, "Grasslands1", 1),
    ]
    assert [one.chance for one in drops] == pytest.approx([1 / 75, 74 / 75])
