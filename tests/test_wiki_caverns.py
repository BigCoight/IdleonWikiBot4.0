"""The Caverns' data page, and the game rules it is ported from."""

from __future__ import annotations

import json

import pytest

from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.subjects.caverns import villagers
from idleonwikibot.core.wiki.subjects.caverns.page import caverns_data


def _exp(villager: int, reaching: int) -> int:
    page = caverns_data(None, "1.22")  # type: ignore[arg-type]
    rows = json.loads(page.text)["villagers"]
    return int(rows[villager]["exp"][reaching - 2])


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
    page = caverns_data(None, "1.22")  # type: ignore[arg-type]
    rows = json.loads(page.text)["villagers"]
    assert [row["villager"] for row in rows] == [0, 1, 2, 3, 4]
    assert {len(row["exp"]) for row in rows} == {villagers.MOST_LEVEL - 1}


def test_the_page_is_json_data_the_bot_may_send() -> None:
    page = caverns_data(None, "1.22")  # type: ignore[arg-type]
    assert data_pages.only_data([page]) == [page]
    assert page.title == "Module:Caverns/data.json"


@pytest.mark.slow
def test_the_rule_is_the_one_ported(real_decipherer: Decipherer) -> None:
    # A patch that changes a curve fails here rather than publishing the old one.
    level = 'Holes("VillagerLV", t, 0)'
    assert real_decipherer.decipher("Holes", "VillagerExpREQ").formula == (
        f"if {level} == 1 and t == 0:\n"
        "    return 5\n"
        "elif t == 0:\n"
        f"    return 10 * ((10 + 7 * pow({level}, 2.1)) * pow(2.1, {level})"
        f" * (1 + 0.75 * max(0, {level} - 4)) * pow(3.4, min(1, max(0, floor("
        f"(100000 + save.DoOnceREAL) / 100247.3))) * max(0, {level} - 12)) - 1.5)\n"
        "elif t == 1:\n"
        f"    return 30 * (10 + 6 * pow({level}, 1.8)) * pow(1.57, {level})\n"
        "elif t == 2:\n"
        f"    return 50 * (10 + 5 * pow({level}, 1.7)) * pow(1.4, {level})\n"
        "elif t == 3:\n"
        f"    return 120 * (30 + 10 * pow({level}, 2)) * pow(2, {level})\n"
        "elif t == 4:\n"
        f"    return 500 * (10 + 5 * pow({level}, 1.3)) * pow(1.13, {level})\n"
        "else:\n"
        "    return 10 * pow(10, 20)"
    )


def _layer(cavern: int, layer: int) -> dict[str, int]:
    page = caverns_data(None, "1.22")  # type: ignore[arg-type]
    rows = json.loads(page.text)["layers"][cavern]["layers"]
    found: dict[str, int] = rows[layer - 1]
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


class TestTheLayerRules:
    """The two rules `layers` ports, as the game writes them."""

    pytestmark = pytest.mark.slow

    def test_efficiency(self, real_decipherer: Decipherer) -> None:
        assert real_decipherer.decipher("Holes", "MotherlodeEffBase").formula == (
            "return 20000 * (1 + 99 * floor(t / 3)) * pow(1.8, 1 + "
            "save.Holes[11][round(1 + 2 * t)])"
        )

    def test_resource(self, real_decipherer: Decipherer) -> None:
        rule = real_decipherer.decipher("Holes", "TotalOreREQ").formula
        assert rule.startswith(
            "return (1 + 99 * floor(t / 3)) * (200 * pow(2.2, 1 + "
            "save.Holes[11][round(1 + 2 * t)]) / (1 + ("
        )
