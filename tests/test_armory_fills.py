"""The Royal Armory's filled descriptions, checked on build 1.22.

Each test pins one kind of fill against the game's code: `{` per level, `}` as a
multiplier, `$` from the upgrade's own level, from a constant, as a chance,
from another upgrade, and the three rows the screen fills with sentences or
lists (Trading Rank, Compounding Outposting, Kingdom Sovereignty).
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world7.armory_fills import ARMORY_FILLS
from idleonwikibot.repos.published import published
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects import royal_armory
from idleonwikibot.subjects.royal_armory.fills import without_saved


@pytest.fixture(scope="module")
def v122(extracted: Callable[..., Version]) -> Version:
    return extracted("1.22")


@pytest.fixture(scope="module")
def shelves(v122: Version) -> dict[int, dict[str, Any]]:
    rows = royal_armory.royal_armory_rows(Source.for_version(v122))
    return {row["shelf"]: row for row in rows if row["shelf"] is not None}


def test_the_screen_fills_dollar_for_these_rows(v122: Version) -> None:
    fills = published(ARMORY_FILLS).load(v122).row()
    assert fills.rows == [0, 1, 17, 18, 19, 21, 23, 37, 39, 40, 41, 42, 44, 50, 51, 52, 53,
                          68, 71, 79]
    assert fills.ranges == [[20, 26], [60, 67]]


def test_the_constants_are_the_codes(v122: Version) -> None:
    fills = published(ARMORY_FILLS).load(v122).row()
    assert (fills.worker_base, fills.guard_base, fills.militia_base) == (50, 25, 4000)
    assert (fills.support_base, fills.savage_base, fills.purify_base) == (200, 5, 200)
    assert (fills.parchment_chance, fills.marble_base, fills.recycle_cap) == (0.001, 1000, 0.75)


def test_a_brace_is_the_bonus_per_level(shelves: dict[int, dict[str, Any]]) -> None:
    # The maintainer's expectations for shelves 2, 3 and 5, checked: +1, +4%, +1.
    assert shelves[2]["bonus"] == "+{1 per level} Talent PTS for the Royal Guardian class."
    assert "a {4 per level}% chance" in shelves[3]["bonus"]
    assert "+{1 per level} PTS" in shelves[5]["bonus"]


def test_a_closing_brace_is_one_plus_the_bonus(shelves: dict[int, dict[str, Any]]) -> None:
    assert "give {1 + 0.01 per level}x higher" in shelves[36]["bonus"]


def test_a_dollar_from_the_upgrades_own_level(shelves: dict[int, dict[str, Any]]) -> None:
    assert "+{50 + 10 per level}% Collection Rate" in shelves[16]["bonus"]
    assert "gives {1 + 0.2 per level} EXP/hr" in shelves[13]["bonus"]
    # 1 + (200 + level) / 100: 3.01x at level 1, not the "standard 2x" the text names.
    assert "get a {3 + 0.01 per level}x bonus" in shelves[64]["bonus"]


def test_a_dollar_that_is_a_constant(shelves: dict[int, dict[str, Any]]) -> None:
    assert "+{{Numdisplay|25}}% Collection Rate" in shelves[22]["bonus"]


def test_a_chance_goes_through_chancedisplay(shelves: dict[int, dict[str, Any]]) -> None:
    # Shelf 8 has one level: its chance does not change per level; Parchment
    # Surplus raises it.
    assert "a {{Chancedisplay|0.001}} chance" in shelves[8]["bonus"]
    assert shelves[8]["explain"] == [
        "Parchment Surplus (shelf 33) makes Parchments 1% more likely per level."
    ]


def test_a_dollar_that_follows_another_upgrade(shelves: dict[int, dict[str, Any]]) -> None:
    assert "at a rate of {{Numdisplay|4000}}/hr" in shelves[14]["bonus"]
    assert shelves[14]["explain"] == [
        "Mighty Militia (shelf 21) adds {{Numdisplay|1000}} per level."
    ]


def test_trading_ranks_step_falls_by_one_a_level(shelves: dict[int, dict[str, Any]]) -> None:
    assert shelves[12]["bonus"].endswith("@ You now get +1 additional PTS every X Ranks")
    assert shelves[12]["explain"] == ["X is 10 at level 1 and falls by 1 each level, to 5 at level 6."]


def test_compounding_outposting_names_its_four_choices(shelves: dict[int, dict[str, Any]]) -> None:
    assert "Currently giving" not in shelves[17]["bonus"]
    assert shelves[17]["explain"][:4] == [
        "Construction Build Rate: 1 + 10 × N ÷ (40 + N)x",
        "Research EXP Gain: 1 + 2 × N ÷ (40 + N)x",
        "Spelunking Stamina Regen: 1 + 1 × N ÷ (40 + N)x",
        "Minehead Currency Gain: 1 + 4 × N ÷ (40 + N)x",
    ]


def test_kingdom_sovereignty_lists_its_recruits(shelves: dict[int, dict[str, Any]]) -> None:
    units = shelves[28]["units"]
    assert len(units) == 36
    assert units[0] == {"level": 1, "unit": "Commander", "world": 1}
    assert units[9] == {"level": 10, "unit": "Knight", "world": 3}
    assert "Next Unit" not in shelves[28]["bonus"]


def test_no_shelf_keeps_an_unfilled_dollar(shelves: dict[int, dict[str, Any]]) -> None:
    assert [shelf for shelf, row in shelves.items() if "$" in row["bonus"]] == []


def test_a_total_from_a_save_is_cut_to_the_end_of_its_line() -> None:
    assert without_saved("+{% Rate. @ Total Bonus:+$%") == "+{% Rate. "
    assert without_saved("Rate. Total Bonus:+$%@Next") == "Rate.@Next"


def test_build_122_royal_marble_lists_each_reached_marbles_base_chance(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.royal_armory import royal_armory_rows

    marble = next(one for one in royal_armory_rows(Source.for_version(extracted("1.22"))) if one.get("marbles"))
    assert marble["name"] == "Royal Marble"
    assert [(one["marble"], one["world"]) for one in marble["marbles"]] == [
        ("Leafy Marble", 1), ("Sandy Marble", 2), ("Frosty Marble", 3), ("Sparkly Marble", 4)]
    assert [round(1 / one["chance"]) for one in marble["marbles"]] == [1000, 1300, 2200, 3700]
    assert "100x" in marble["marbleNote"]
