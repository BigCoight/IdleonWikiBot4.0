"""The classes', sets', general rules' and Divinity's tables drawn from the game, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import expanded
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.classes import Classes
from idleonwikibot.subjects.divinity import Divinity
from idleonwikibot.subjects.mechanics import Mechanics
from idleonwikibot.subjects.set_bonuses import SetBonuses


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    result: dict[str, Any] = json.loads(builder(Source.for_version(version), version.version).text)
    return result


def test_the_pages_are_listed_once() -> None:
    assert data_pages.declared().count(SetBonuses) == 1
    assert data_pages.declared().count(Mechanics) == 1
    assert data_pages.declared().count(Divinity) == 1
    assert data_pages.declared().count(Classes) == 1


def _divinity(version: Version) -> dict[str, Any]:
    """Divinity's declared tables, each its declaration and rows."""
    tables: dict[str, Any] = json.loads(Divinity(Source.for_version(version), version.version).page().text)["_tables"]
    return tables


def test_family_bonuses_follow_the_family_screen(cut: Callable[..., Version]) -> None:
    tables = json.loads(Classes(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    family = expanded(tables["family"])
    assert [one["class"] for one in family[:4]] == ["Warrior", "Archer", "Mage", "Journeyman"]
    # Fillers and Infinilyte, whose text is only a name, are left out; the Arcane Cultist is in.
    assert "Filler" not in [one["class"] for one in family]
    assert family[-1]["class"] == "Arcane Cultist"
    barbarian = next(one for one in family if one["class"] == "Barbarian")
    assert barbarian["curve"] == {"kind": "decay", "x1": 25, "x2": 100, "offset": -29}
    assert barbarian["from"] == 29
    sorcerer = [one for one in expanded(tables["breakpoints"]) if one["class"] == "Elemental Sorcerer"]
    assert (sorcerer[0]["points"], sorcerer[0]["level"]) == (1, 88)
    assert expanded(tables["masters"])[0]["master"] == "Death Bringer"


def test_sets_keep_the_games_order(cut: Callable[..., Version]) -> None:
    sets = json.loads(SetBonuses(Source.for_version(build := cut()), build.version).page().text)["_tables"]["sets"]["rows"]
    assert sets[0]["name"] == "Copper Set"
    # One tool of the set's, listed after the armour.
    assert ([one["head"] for one in sets[0]["needs"] if one["kind"] == "some"], sets[0]["bonus"]) == (["1 tool"], 60)
    assert sets[3]["text"] == "}x Coins Dropped by Monsters"


def test_general_rules(cut: Callable[..., Version]) -> None:
    tables = json.loads(Mechanics(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    assert expanded(tables["giants"])[0] == {"spawned": 0, "chance": 1 / 150}
    assert expanded(tables["library"])[0] == {"talent": "Tiptoe Quickness", "membership": 1}
    # A 50% drop gives one a kill at most until the drop rate reaches 5.
    four = next(one for one in expanded(tables["drops"]) if one["drop_rate"] == 4)
    assert (four["rate"], four["half"]) == ("4.00", 1)
    # A character slot's average level is its family level shared by the characters before it.
    total, average = expanded(tables["slots"])
    # Each value a record, an empty one too: a null would cut a Lua list short.
    assert (total["levels"][1], average["levels"][0]) == ({"value": 8}, {"value": None})


def test_divinity_offerings_and_styles(cut: Callable[..., Version]) -> None:
    tables = _divinity(cut())
    # The game's first row is 49 and 97 at 50% and 100%, not the wiki's 50 and 100.
    assert expanded(tables["offerings"])[0]["costs"] == [1, 5, 10, 25, 49, 97]
    # One column per offering, headed by its odds.
    assert tables["offerings"]["values"]["c_heads"] == ["1%", "5%", "10%", "25%", "50%", "100%"]
    assert [one["name"] for one in expanded(tables["styles"])][:2] == ["Kinesis", "Chakra"]


def test_divinity_styles_open_at_the_games_levels(cut: Callable[..., Version]) -> None:
    styles = _divinity(cut())["styles"]["rows"]
    assert [one["level_required"] for one in styles] == [0, 5, 10, 15, 25, 40, 60, 80]


def test_divinity_gods_grant_what_their_bonus_index_names(cut: Callable[..., Version]) -> None:
    tables = _divinity(cut())
    gods = {one["name"]: one for one in expanded(tables["links"])}
    # Arctis grants the Lab link written on Nobisect's row, and Flutterbis the
    # skill EXP written on Arctis's (GodsInfo[g][13]).
    assert gods["Arctis"]["granted_major"].startswith("This character is always active within the Lab Mainframe")
    assert gods["Flutterbis"]["granted_passive"] == "+{% skill exp"
    assert gods["Flutterbis"]["passive_curve"] == {"kind": "decay", "x1": 150, "x2": 60}
    # A blessing is priced base × increment^level in its god's currency. Its max
    # level has no top (a Coral Kid upgrade raises it 2 a level, with no most), so
    # it publishes no max and no total to the max.
    blessings = {one["name"]: one for one in expanded(tables["blessings"])}
    arctis = blessings["Arctis"]
    assert (arctis["blessing_currency"], arctis.get("blessing_max_level"), arctis.get("total_cost")) == (
        "Treasure", None, None)
    assert arctis["cost_formula"] == "10 * pow(1.15, L)"
    assert [blessings[name]["blessing_currency"] for name in ("Snehebatu", "Harriep", "Omniphau")] == [
        "Bits", "Coins", "Atoms"]
    # The wiki's file for Kattlekruk's name spells it Kattlecruk.
    assert blessings["Kattlekruk"]["name_file"] == "Divine Name- Kattlecruk.png"


def test_god_ranks_are_every_bonus_a_rule_scales_by_them(cut: Callable[..., Version]) -> None:
    rows = {one["stat"] or one.get("name"): one for one in _divinity(cut())["godRanks"]["rows"]}
    assert rows["Damage"]["name"] == "Gods Chosen Children"
    assert (rows["Class EXP"]["form"], rows["Class EXP"]["system"]) == ("power", "Coral Kid")
    assert rows["Divinity EXP"]["perRank"] == 10
    jade = rows["True Godly Blessings"]
    # The game's text says every god; the blessing rule skips Nobisect's own formula.
    assert jade["perRank"] == pytest.approx(0.05)
    assert "Nobisect" not in jade["gods"] and len(jade["gods"]) == 9  # noqa: PLR2004 -- ten gods, one skipped
    assert "except Nobisect's" in jade["note"]
