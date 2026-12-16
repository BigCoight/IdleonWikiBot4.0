"""The Caverns' data page on a cut build: each table as its repository and rules give it."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_5.caverns import Caverns

type Rows = list[dict[str, Json]]


@pytest.fixture(scope="module")
def tables(cut: Callable[..., Version]) -> dict[str, Json]:
    """The page's tables, built once."""
    build = cut()
    payload = Caverns(Source.for_version(build), build.version).payload()["_tables"]
    assert isinstance(payload, dict)
    return payload


def _rows(tables: dict[str, Json], name: str) -> Rows:
    table = tables[name]
    assert isinstance(table, dict) and isinstance(table["rows"], list)
    return [one for one in table["rows"] if isinstance(one, dict)]


def _values(tables: dict[str, Json], *path: str) -> Json:
    found = tables["values"]
    for key in ("values", *path):
        assert isinstance(found, dict)
        found = found[key]
    return found


def _steps(grid: Json, key: str) -> dict[Json, Json]:
    assert isinstance(grid, list)
    row = next(one for one in grid if isinstance(one, dict) and one["key"] == key)
    assert isinstance(row["steps"], list)
    return {step["at"]: step["values"] for step in row["steps"] if isinstance(step, dict)}


def test_the_page_is_json_data_the_bot_may_send(cut: Callable[..., Version]) -> None:
    page = Caverns(Source.for_version(build := cut()), build.version).page()
    assert data_pages.only_data([page]) == [page]
    assert page.title == "Module:Caverns/data.json"


def test_each_villager_s_exp_is_the_rule_at_each_level(tables: dict[str, Json]) -> None:
    # The villager pages' EXP tables, which agree with the rule at every one of their levels.
    villagers: Json = list(_rows(tables, "villagers"))
    first, fourth = _steps(villagers, "0"), _steps(villagers, "3")
    assert (first[1], first[2], fourth[14]) == ([5], [1749], [3912499200])
    # 3.4 ** (level - 12) from level 13 on: without it level 22 would be 3,370,565,715,706.
    late = first[21]
    assert isinstance(late, list) and isinstance(late[0], float | int)
    assert late[0] == pytest.approx(204650614180339000, rel=1e-12)


def test_schematics_follow_the_order_kaipu_lists_them_in(tables: dict[str, Json]) -> None:
    # `BuildCost(t)` reads `HolesInfo[40][t]` as the row at position t.
    rows = _rows(tables, "schematics")
    assert [(one["name"], one["cost"]) for one in rows[:3]] == [("Opal Dividends", 6), ("Better Buckets", 8),
                                                               ("Loadin' some 'Lode", 12)]
    assert len(rows) == 106


def test_majiks_leave_out_the_unmade_and_write_their_rule(tables: dict[str, Json]) -> None:
    majiks = _values(tables, "majiks")
    assert isinstance(majiks, dict)
    hole = majiks["0"]
    assert isinstance(hole, list)
    assert [(one["name"], one["bonus"]) for one in hole[:2] if isinstance(one, dict)] == [
        ("Monumental Vibes", "floor(25 * L)"), ("String is Strung", "floor(L)")]
    named = [one["name"] for group in majiks.values() if isinstance(group, list) for one in group if isinstance(one, dict)]
    assert "Confused Bonus" not in named
    # The one majik that compounds: CosmoBonusQTY(2, 1).
    assert {"Beeg Beeg Forge": "floor(max(1, pow(3, L)))"}.items() <= {
        one["name"]: one["bonus"] for group in majiks.values() if isinstance(group, list)
        for one in group if isinstance(one, dict)}.items()


def test_the_lamp_s_bonuses_are_its_rule_in_each_wish_s_count(tables: dict[str, Json]) -> None:
    bonuses = {one["name"]: one.get("bonuses") for one in _rows(tables, "lamp")}
    assert bonuses["World 4 Stuff"] == ["25 * L", "10 * L", "8 * L"]
    # Infinite Resources reads its own count by a branch of its own.
    assert bonuses["Infinite Resources"] == ["25 * L"]
    assert bonuses["More Wishes"] is None
    assert _steps(_values(tables, "grids", "lampCosts"), "More Wishes")[2] == [9]


def test_amplifiers_carry_their_most_levels_and_score_multiplier(tables: dict[str, Json]) -> None:
    assert [one["maxLevel"] for one in _rows(tables, "amplifiers")] == [100, 100, 20, 100, 30, 20, 24, 40]
    assert _steps(_values(tables, "grids", "ampMulti"), "0") == {0: [1], 1: [1.11]}


def test_measurements_name_their_stat_and_price_by_level(tables: dict[str, Json]) -> None:
    first = _rows(tables, "measurements")[0]
    assert (first["stat"], first["costResource"], first["approachesCap"]) == ("TOME SCORE", 3, True)
    assert first["cost"] == "(250 + 50 * L) * pow(1.1, L)"


def test_jar_and_note_prices_follow_their_rules(tables: dict[str, Json]) -> None:
    # One jar rule: its grid is the steps alone.
    jars = _values(tables, "grids", "jarCosts")
    assert isinstance(jars, list) and jars[:2] == [{"at": 0, "values": [50]}, {"at": 1, "values": [679]}]
    assert _values(tables, "harp", "rules") == {"divisor": 4, "opalBase": 0.2}
    assert _values(tables, "bellOdds") == {"base": 0.6, "per": 0.8, "most": 0.9}


def test_each_justice_case_carries_how_it_is_picked(tables: dict[str, Json]) -> None:
    cases = {one["index"]: one for one in _rows(tables, "justiceCases")}
    assert cases[25]["appears"] == [{"when": [{"every": 5, "at": 0}, {"stat": "h", "op": ">", "value": 2},
                                              {"chance": ".4*h/(h+20)"}]}]
    assert cases[59]["redrawn"] == [[{"mark": "ScareLegal", "held": False}]]
    assert cases[60]["changes"] == [{"stat": "c", "value": "Math.round(c+Math.abs(6*approve_c))",
                                     "when": [{"verdict": 0}, {"chance": "1/3"}]}]
    assert cases[0]["approve"] == [{"currency": "c", "amount": -1, "scaled": True}, {"currency": "h", "amount": 2, "scaled": True}]


def test_a_speaker_s_arrival_changes_the_currencies(tables: dict[str, Json]) -> None:
    hand = [one for one in _rows(tables, "justiceChanges")
            if isinstance(when := one["when"], list) and {"npc": 1} in when and {"mark": "HandLaw", "held": True} in when]
    assert sorted((str(one["stat"]), str(one["value"])) for one in hand) == [("c", "Math.ceil(c+4)"), ("h", "Math.ceil(h+-2)")]


def test_bravery_names_a_foe_past_its_list_by_the_overflow_rule(tables: dict[str, Json]) -> None:
    foes = _values(tables, "braveryLines", "foes")
    assert isinstance(foes, list) and isinstance(foes[-1], dict)
    assert foes[-1]["foe"] == ";] BORED GAMER 1"
    assert _values(tables, "justiceEndings", "none") is not None
