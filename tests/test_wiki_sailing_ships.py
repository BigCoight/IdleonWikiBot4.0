"""Sailing's data page: the ship upgrade tables, the islands, artifacts and captains,
and the game rules they are ported from."""

from __future__ import annotations

import json
from types import SimpleNamespace
from typing import Any

import pytest

from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.wiki import data_pages
from idleonwikibot.models.world6.emporium_unlock import EmporiumUnlock
from idleonwikibot.repos.world5.sailing_artifact_repo import SailingArtifactRepo
from idleonwikibot.repos.world5.sailing_captain_bonus_repo import SailingCaptainBonusRepo
from idleonwikibot.repos.world5.sailing_island_repo import SailingIslandRepo
from idleonwikibot.repos.world6.emporium_unlock_facts import EmporiumUnlockFacts
from idleonwikibot.subjects import sailing
from idleonwikibot.subjects.sailing import SailingShips

#: The treasure each ship slot pays in, as the article's table headers show them.
LOOT_TYPES = [0, 0, 0, 0, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 30]
SPEED_TYPES = [0, 1, 1, 3, 5, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]


class _Repo:
    def __init__(self, rows: list[tuple[str, Any]]) -> None:
        self.rows = rows

    def items(self) -> list[tuple[str, Any]]:
        return self.rows

    @property
    def as_list(self) -> list[Any]:
        return [row for _key, row in self.rows]


class _Source:
    """A source holding the three Sailing repositories, as given; empty by default."""

    def __init__(self, by_class: dict[type, list[tuple[str, Any]]] | None = None) -> None:
        self.by_class = by_class or {}

    def repo(self, repo_class: type) -> _Repo:
        return _Repo(self.by_class.get(repo_class, []))


EMPTY: Any = _Source()


def _island(artifacts: int) -> SimpleNamespace:
    return SimpleNamespace(distance=25, unlock_quantity=10, exp_per_trip=2, artifacts=artifacts)


def _artifact(name: str, qty: int = 1) -> tuple[str, SimpleNamespace]:
    forms = {f"{form}_bonus": f"{name} {form}" for form in sailing.FORMS}
    return name, SimpleNamespace(qty_bonus=qty, bonus=f"+{{% {name}", **forms)


def _table(kind: str) -> dict[str, object]:
    return sailing.upgrade_table(sailing.LOOT if kind == "loot" else sailing.SPEED)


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
    page = SailingShips(EMPTY, "1.22").page()
    assert data_pages.only_data([page]) == [page]
    assert page.title == "Module:SailingShips/data.json"
    assert json.loads(page.text)["_generated"]["from"] == "1.22"


def test_an_articles_upgrade_table_call_draws_that_kinds_table() -> None:
    ships = SailingShips(EMPTY, "1.22")
    assert ships.call_for("table", "|upgrade=loot|caption=Loot") == ("loot", "|caption=Loot")
    assert ships.call_for("captains", "") == ("captains", "")
    # Upgrade 0 is drawn without costs, one empty cell a ship.
    first = json.loads(ships.page().text)["_tables"]["speed"]["rows"][0]
    assert (first["upgrade_shown"], first["value"], first["costs"][0]) == ("0", 10, {"cost": None})


def test_an_artifacts_text_is_drawn_as_the_game_draws_it() -> None:
    # The amount the brace stands for; a save's value as X; a line break at @; no running total.
    assert sailing.game_text("+{% Coins @ Total Bonus: +}% coins", 2) == "+2% Coins"
    assert sailing.game_text("}x Loot@also $") == "Xx Loot<br>also X"


def test_an_island_takes_the_next_artifacts_and_the_edge_holds_four() -> None:
    names = [f"A{n}" for n in range(24)]
    islands = [(f"I{n}", _island(1)) for n in range(15)] + [("World's End", _island(2))]
    source: Any = _Source({
        SailingIslandRepo: islands,
        SailingArtifactRepo: [_artifact(name) for name in names],
        EmporiumUnlockFacts: [("34", EmporiumUnlock(upgrade=34, set_list="IslandInfobox", set_at=[14, 2],
                                                     set_value=4))],
    })
    drawn = sailing.islands(source)
    assert drawn[0]["artifacts"] == ["A0"]
    assert drawn[0]["treasures"] == [1, 2]
    assert drawn[14]["artifacts"] == ["A14", "A15", "A16", "A17"]
    assert drawn[-1]["artifacts"] == ["A18", "A19"]
    assert drawn[-1]["treasures"] == [31, 32]


def test_an_artifact_publishes_the_amount_its_brace_stands_for() -> None:
    source: Any = _Source({SailingArtifactRepo: [_artifact("Genie Lamp", qty=2)]})
    one = sailing.artifacts(source)[0]
    assert one["bonusQty"] == 2
    assert one["bonus"] == "+{% Genie Lamp"
    assert one["forms"][-1] == "Genie Lamp verisimilitude"


def test_a_captain_bonus_rolls_as_the_game_rolls_it() -> None:
    # The live table's Boat Speed row: min 10, max 60.
    source: Any = _Source({
        SailingCaptainBonusRepo: [("0", SimpleNamespace(min=10, max=60, bonus="+{% Boat Speed"))],
    })
    speed = sailing.captains(source)[0]
    assert speed["least"] == 1
    assert speed["most"] == [4, 11, 18, 26, 33, 40, 47]
    assert speed["leastTopTier"] == 30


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
