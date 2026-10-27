"""The Caverns' data page, and the game rules it is ported from."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_5.the_caverns import layers, villagers
from idleonwikibot.subjects.world_5.the_caverns.page import Caverns, _payload


def _exp(villager: int, reaching: int) -> int:
    return int(villagers.villager_rows()[villager]["exp"][reaching - 2])


def test_each_villager_matches_the_article_it_replaces() -> None:
    # Values from the villager pages' EXP tables, which agree with the rule at
    # every one of their 402 levels.
    assert _exp(0, 2) == 5
    assert _exp(0, 3) == 1749
    assert _exp(1, 2) == 754
    assert _exp(2, 2) == 1050
    assert _exp(3, 15) == 3912499200
    assert _exp(4, 2) == 8475


def test_polonai_takes_the_late_multiplier_from_level_13() -> None:
    # 3.4 ** (level - 12) from level 13 on. The article's 204,650,614,180,339,000
    # at level 22 is this; without the multiplier it would be 3,370,565,715,706.
    assert _exp(0, 22) == pytest.approx(204650614180339000, rel=1e-12)


def test_every_villager_is_published_to_the_same_level() -> None:
    rows = villagers.villager_rows()
    assert [row["villager"] for row in rows] == [0, 1, 2, 3, 4]
    assert {len(row["exp"]) for row in rows} == {villagers.MOST_LEVEL - 1}


def test_the_page_is_json_data_the_bot_may_send(cut: Callable[..., Version]) -> None:
    page = Caverns(Source.for_version(build := cut()), build.version).page()
    assert data_pages.only_data([page]) == [page]
    assert page.title == "Module:Caverns/data.json"


def _layer(cavern: int, layer: int) -> dict[str, int]:
    found: dict[str, int] = layers.layer_rows()[cavern]["layers"][layer - 1]
    return found


def test_a_layer_shows_a_quarter_of_the_efficiency_rule() -> None:
    # The Motherlode, Hive and Evertree tables all read 9,000 and 440 at layer
    # 1: 0.25 * 20000 * 1.8 and 200 * 2.2. The screen draws `.25 *` the rule.
    for cavern in (0, 1, 2):
        assert _layer(cavern, 1) == {"layer": 1, "efficiency": 9000, "required": 440}
    assert _layer(0, 21)["efficiency"] == 1147341259
    assert _layer(0, 21)["required"] == 3103889794


def test_the_fourth_cavern_takes_a_hundred_times_as_much() -> None:
    assert _layer(3, 1) == {"layer": 1, "efficiency": 900000, "required": 44000}


@pytest.fixture(scope="module")
def page(cut: Callable[..., Version]) -> dict[str, Any]:
    """Build 1.22's Caverns page once for the section tests below."""
    built: dict[str, Any] = _payload(Source.for_version(build := cut()), build.version)
    return built


def test_schematics_follow_the_order_kaipu_lists_them_in(page: dict[str, Any]) -> None:
    # `BuildCost(t)` reads `HolesInfo[40][t]` as the row at position t. Read the
    # other way, position 2 would take the 3rd Bucket's flat 850.
    first = page["schematics"][:3]
    assert [(s["name"], s["cost"], s["currency"], s["level"]) for s in first] == [
        ("Opal Dividends", 6, 0, 1),
        ("Better Buckets", 8, 0, 1),
        ("Loadin' some 'Lode", 12, 0, 1),
    ]
    assert len(page["schematics"]) == 106


def test_a_schematic_past_the_first_tier_takes_its_curve(page: dict[str, Any]) -> None:
    # The article's price for DNA Rock Tumbler, position 7: 50 * 1.28 ** (7 + 2).
    assert page["schematics"][7]["cost"] == 461


def test_majiks_leave_out_the_unmade_and_carry_their_cap(page: dict[str, Any]) -> None:
    hole, village, idleon = page["majiks"]
    assert [m["maxLevel"] for m in hole] == [4, 5, 3, 5, 5]
    assert all(m["name"] != "Confused Bonus" for m in village + idleon)
    assert idleon[1]["compounds"] == 3


def test_fountain_upgrades_are_listed_in_unlock_order(page: dict[str, Any]) -> None:
    regular = page["fountain"][0]
    assert regular[0]["name"] == "Fountain Filling"
    assert (regular[0]["currency"], regular[0]["baseCost"], regular[0]["costScaling"]) == (30, 1, 1.1)


def test_measurements_name_their_stat_and_currency(page: dict[str, Any]) -> None:
    first = page["measurements"][0]
    assert (first["stat"], first["currency"]) == ("TOME SCORE", 3)


def test_monument_rewards_decay_from_thirty(page: dict[str, Any]) -> None:
    bravery = page["monuments"][0]["rewards"]
    assert [r["decays"] for r in bravery].count(True) == 2
    assert bravery[9]["value"] == 250


def test_jar_and_note_prices_follow_their_rules(page: dict[str, Any]) -> None:
    assert [j["cost"] for j in page["jars"]["jars"][:3]] == [None, 50, 679]
    assert [n["cost"] for n in page["harp"]["notes"][:3]] == [None, 150.0, 1909.19]
    assert [g["points"] for g in page["gambit"][:2]] == [3000, 5024]


def test_the_bell_s_ring_bonuses_and_clean_odds(cut: Callable[..., Version]) -> None:
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.world_5.the_caverns import buff_caverns

    source = Source.for_version(cut())
    bonuses = buff_caverns.bell_bonus_rows(source)
    assert (bonuses[0]["text"], bonuses[0]["perLevel"]) == ("+{% BUCKET|FILL RATE", 10)
    assert buff_caverns.bell_odds(source) == {"base": 0.6, "per": 0.8, "most": 0.9}


def test_the_harp_s_note_shares_and_opal_odds(cut: Callable[..., Version]) -> None:
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.world_5.the_caverns import buff_caverns

    assert buff_caverns.harp_rows(Source.for_version(cut()))["rules"] == {"divisor": 4, "opalBase": 0.2}
