"""Sailing's ship upgrade tables, and the game rules they are ported from."""

from __future__ import annotations

import json

import pytest

from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.subjects import sailing

#: The treasure each ship slot pays in, as the article's table headers show them.
LOOT_TYPES = [0, 0, 0, 0, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 30]
SPEED_TYPES = [0, 1, 1, 3, 5, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]


def _table(kind: str) -> dict[str, object]:
    page = sailing.sailing_ships_data(None, "1.22")  # type: ignore[arg-type]
    table: dict[str, object] = json.loads(page.text)[kind]
    return table


def _cost(kind: str, upgrade: int, ship: int) -> int:
    rows = _table(kind)["rows"]
    assert isinstance(rows, list)
    return int(rows[upgrade]["costs"][ship - 1])


def test_each_ship_pays_in_the_treasure_its_column_shows() -> None:
    assert _table("loot")["costTypes"] == LOOT_TYPES
    assert _table("speed")["costTypes"] == SPEED_TYPES


def test_a_cost_below_a_million_is_floored() -> None:
    # 9 * (1.17 - 0.12/201) = 10.52. The article wrote 11: it rounded, and 796
    # of its 3,020 loot cells were one too high for it.
    assert _cost("loot", 2, 1) == 10
    assert _cost("loot", 50, 5) == 41661
    assert _cost("loot", 100, 20) == 950231


def test_a_cost_above_a_million_is_the_nearest_whole() -> None:
    # 10,993,462,584.45 in the game, which leaves it unfloored.
    assert _cost("loot", 150, 1) == 10993462584


def test_upgrade_zero_costs_nothing_and_is_not_priced() -> None:
    rows = _table("speed")["rows"]
    assert isinstance(rows, list)
    assert rows[0] == {"upgrade": 0, "costs": None, "value": 10}
    assert len(rows) == 151


def test_values_follow_the_base_of_boat_value_and_boat_speed() -> None:
    loot, speed = _table("loot")["rows"], _table("speed")["rows"]
    assert isinstance(loot, list) and isinstance(speed, list)
    assert [loot[n]["value"] for n in (0, 1, 3, 8, 150)] == [5, 7, 11, 29, 48905]
    assert [speed[n]["value"] for n in (0, 1, 3, 7)] == [10, 15, 25, 52]


def test_the_page_is_json_data_the_bot_may_send() -> None:
    page = sailing.sailing_ships_data(None, "1.22")  # type: ignore[arg-type]
    assert data_pages.only_data([page]) == [page]
    assert page.title == "Module:SailingShips/data.json"
    assert json.loads(page.text)["_generated"]["from"] == "1.22"


class TestTheRulesThePortCopies:
    """The game's own text for every rule `sailing` ports.

    A patch that changes one fails here, before the wiki is sent numbers from
    the old rule.
    """

    pytestmark = pytest.mark.slow

    def test_cost_type(self, real_decipherer: Decipherer) -> None:
        assert real_decipherer.decipher("Sailing", "BoatUpgCostType").formula == (
            "if i == 0:\n"
            "    return if t < 4 then 0 else min(30, 1 + 2 * (t - 4))\n"
            "elif t < 2:\n"
            "    return t\n"
            "elif t < 5:\n"
            "    return 1 + 2 * (t - 2)\n"
            "else:\n"
            "    return min(30, 2 * (t - 4))"
        )

    def test_cost(self, real_decipherer: Decipherer) -> None:
        level = "cache.DNSM.SailzDN2"
        curve = f"{level} / ({level} + 200), {level})"
        assert real_decipherer.decipher("Sailing", "BoatUpgCostQty").formula == (
            f"{level} = save.Boats[floor(t)][round(3 + 2 * i)]\n"
            "cache.DNSM.SailzCR = 1 / (1 + max(0, 0.43 * "
            'Summoning("EventShopOwned", 55, 0)))\n'
            f"SailzDN2_value3 = (2 + {level}) * pow(1.12 - 0.07 * {curve}"
            " * cache.DNSM.SailzCR\n"
            'if Sailing("BoatUpgCostType", t, i) == 0:\n'
            f"    SailzDN2_value = (5 + 4 * {level}) * pow(1.17 - 0.12 * {curve}"
            " * cache.DNSM.SailzCR\n"
            "    return if SailzDN2_value < 1000000 then floor(SailzDN2_value)"
            " else SailzDN2_value\n"
            'elif Sailing("BoatUpgCostType", t, i) % 2 == 1:\n'
            f"    SailzDN2_value2 = (5 + 2 * {level}) * pow(1.15 - 0.1 * {curve}"
            " * cache.DNSM.SailzCR\n"
            "    return if SailzDN2_value2 < 1000000 then floor(SailzDN2_value2)"
            " else SailzDN2_value2\n"
            "elif SailzDN2_value3 < 1000000:\n"
            "    return floor(SailzDN2_value3)\n"
            "else:\n"
            "    return SailzDN2_value3"
        )

    def test_loot_value_base(self, real_decipherer: Decipherer) -> None:
        rule = real_decipherer.decipher("Sailing", "BoatValue").formula
        assert rule.startswith("Boats_entry = save.Boats[floor(t)][3]\n")
        assert "(5 + (2 + pow(floor(Boats_entry / 8), 2)) * Boats_entry)" in rule

    def test_speed_base(self, real_decipherer: Decipherer) -> None:
        rule = real_decipherer.decipher("Sailing", "BoatSpeed").formula
        assert "Boats_entry = save.Boats[floor(t)][5]\n" in rule
        assert "(10 + (5 + pow(floor(Boats_entry / 7), 2)) * Boats_entry)" in rule
