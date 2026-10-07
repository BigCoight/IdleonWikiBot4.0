"""The Royal Guardian's statues, Orblet Shop, flairs, outposts and Command Rank, on build 1.22.

Expected values are worked by hand from the game's constants, not from the
code under test: a restore is ``1 / [25, 50, 100, 250, ...][n]``; a flair tier
``10 · (n + 1) · 5^tier`` marbles and ``1 + 2 · (300T + 100⌊T/2⌋ + 200⌊T/3⌋)/100``
statue EXP; an Orblet price ``L + base · scale^L``, floored.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import expanded
from idleonwikibot.repos.item.birthday_card_repo import BirthdayCardRepo
from idleonwikibot.repos.item.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world7.orblet_glorification_repo import OrbletGlorificationRepo
from idleonwikibot.repos.world7.orblet_market_price_repo import OrbletMarketPriceRepo
from idleonwikibot.repos.world7.outpost_command_rank_facts import OutpostCommandRankFacts
from idleonwikibot.repos.world7.royal_outpost_repo import RoyalOutpostRepo
from idleonwikibot.repos.world7.royal_statue_repo import RoyalStatueRepo
from idleonwikibot.subjects.birthday_card import BirthdayCard
from idleonwikibot.subjects.royal_armory import royal_armory_rows
from idleonwikibot.subjects.royal_guardian import RoyalGuardian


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
    # Briny Marble drops only on World 7 outposts, which the kingdom does not reach.
    assert (power.obtainable, coral.obtainable) == (True, False)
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
    ranks = OutpostCommandRankFacts.load(extracted("1.22")).as_list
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


def _tables(version: Version) -> dict[str, Any]:
    result: dict[str, Any] = json.loads(RoyalGuardian(Source.for_version(version), "1.22").page().text)["_tables"]
    return result


def test_the_royal_guardian_page_leaves_out_unwritten_statues(extracted: Callable[[str], Version]) -> None:
    statues = _tables(extracted("1.22"))["statues"]["rows"]
    assert [one["shown_name"] for one in statues] == [
        "Heracles the Mighty", "Plutus the Prosperous", "Ymir the Frostborne", "Minerva the Resolute",
    ]
    # `}` at level 1 is 1 + 200/100: a curve of 2.85 + 0.15 a level.
    assert statues[0]["curve"] == {"kind": "add", "per": 0.15, "base": 2.85}
    assert statues[0]["restore_item"] == "Leafy Marble"


def test_glorification_is_priced_as_a_purchase_takes_it(extracted: Callable[[str], Version]) -> None:
    orblets = _tables(extracted("1.22"))["orblets"]["rows"]
    glory = next(one for one in orblets if one["kind"] == "glory")
    assert (glory["price"], glory["price_note"]) == (32, "The shop shows 25 before the first; every purchase takes 32.")
    # No level price: the level never rises past the one the purchase sets.
    assert glory["cost_formula"] is None
    assert all(one["cost_formula"] for one in orblets if one["kind"] == "upgrade")


def test_flairs_and_outposts_are_named_for_the_reader(extracted: Callable[[str], Version]) -> None:
    tables = _tables(extracted("1.22"))
    assert tables["flairs"]["values"]["tier_heads"] == ["Tier 1 (7x)", "Tier 2 (15x)", "Tier 3 (25x)"]
    first = expanded(tables["flairs"])[0]
    assert (first["statue"], first["marble"], first["costs"]) == (
        "Power Statue", "Leafy Marble", [{"cost": 10}, {"cost": 50}, {"cost": 250}])
    outpost = expanded(tables["outposts"])[0]
    assert (outpost["map"], outpost["world"]) == ("Spore Meadows", "Blunder Hills")
    assert outpost["kills"] == pytest.approx(156.394, abs=1e-3)


def test_the_command_rank_card_carries_its_units(extracted: Callable[[str], Version]) -> None:
    rows = royal_armory_rows(Source.for_version(extracted("1.22")))
    command = [one for one in rows if one.get("commandRanks")]
    assert [one["row"] for one in command] == [73]
    ranks = command[0]["commandRanks"]
    assert (ranks["cycle"], ranks["glorifiedAdds"], len(ranks["ranks"])) == (4, "Worker", 8)


def test_the_birthday_card_page_names_the_recipe_by_its_item(extracted: Callable[[str], Version]) -> None:
    page = json.loads(BirthdayCard(Source.for_version(extracted("1.22")), "1.22").page().text)
    drops = expanded(page["_tables"]["drops"])
    assert [(one["item"], one["drop_kind"]) for one in drops] == [("Birthday Hat", "recipe"), ("Spore Cap", "item")]


def test_an_unwritten_map_name_is_left_out_of_the_outposts(extracted: Callable[[str], Version]) -> None:
    outposts = _tables(extracted("1.22"))["outposts"]["rows"]
    # Map 324 is named `fillername` by the game: an outpost the rule allows, with no name.
    assert "fillername" not in {one["map"].lower() for one in outposts}


def test_only_the_worlds_the_armory_can_reach_are_drawn(extracted: Callable[[str], Version]) -> None:
    # Kingdom Expansions 2-4 are on Armory shelves in 1.22 and 5-8 on none, so
    # the kingdom reaches Worlds 1-4; a marble drops only on its own world's
    # outposts, so Toasty, Wispy and Briny are not obtainable.
    repo = RoyalOutpostRepo.load(extracted("1.22")).as_list
    assert {one.world for one in repo if one.world_reached} == {0, 1, 2, 3}
    tables = _tables(extracted("1.22"))
    assert len(expanded(tables["outposts"])) == 67
    assert {one["marble"] for one in expanded(tables["flairs"])} == {
        "Leafy Marble", "Sandy Marble", "Frosty Marble", "Sparkly Marble",
    }
    assert len(expanded(tables["flairs"])) == 24
