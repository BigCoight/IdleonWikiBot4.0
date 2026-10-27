"""Breeding's mobs and upgrades, Gaming's Superbits and Palette, and the Dungeon ranks, on build 1.22.

The upgrade costs and Superbit costs are the live wiki tables' own figures,
which the game's formulas reproduce.
"""

from __future__ import annotations

import json
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.subjects.world_1.dungeons.dungeons import Dungeons
from idleonwikibot.subjects.world_4.breeding.breeding import Breeding
from idleonwikibot.subjects.world_4.breeding.breeding_tables import mobs, upgrades
from idleonwikibot.subjects.world_5.gaming.palette import palette
from idleonwikibot.subjects.world_5.gaming.superbits import superbit_text, superbits


def test_a_worlds_mobs_unlock_one_after_another(cut_source: Source) -> None:
    found = mobs(cut_source)
    assert len(found) == 68
    assert (found[0]["name"], found[0].get("from")) == ("Green Mushroom", None)
    assert found[1]["from"] == "Green Mushroom"
    worlds = [one["world"] for one in found]
    assert worlds == sorted(worlds) and set(worlds) == {1, 2, 3, 4}


def test_upgrades_open_and_cost_as_the_game_says(cut_source: Source) -> None:
    rows = {one["index"]: one for one in upgrades(cut_source)}
    # Slot n opens at 5n + 5 * max(0, n - 6): 30 for the seventh, 40 for the eighth.
    assert [rows[at]["unlock"] for at in (1, 2, 7, 8, 12)] == [1, 5, 30, 40, 80]
    assert round(rows[1]["dna"]) == 4636
    assert rows[12]["mealCost"] == pytest.approx(4.59859e141, rel=1e-5)


def test_an_upgrades_formula_fills_its_text(cut_source: Source) -> None:
    rows = {one["index"]: one for one in upgrades(cut_source)}
    assert rows[6]["effect"] == "+{6 per level}% Mob Damage"
    assert rows[11]["effect"] == "{ceil(12 × level^0.698)}% Chance"
    egg = rows[5]
    assert egg["atMax"] == 3.5
    assert egg["achievement"]["name"] == "Gilded Shells"
    assert egg["achievement"]["atMax"] == pytest.approx(3.85)


def test_the_mobs_carry_their_world_and_the_upgrades_leave_slot_zero_out(cut_source: Source) -> None:
    tables = json.loads(Breeding(cut_source, cut_source.version.version).page().text)["_tables"]
    # Module:Breeding draws a tab per world; the data holds no layout.
    assert "tabs" not in tables["mobs"] and "columns" not in tables["mobs"]
    squirrel = expanded(tables["mobs"])[1]
    assert (squirrel["world"], squirrel["normal_file"]) == (1, "Squirrel Walking.gif")
    # The shiny bonus split as the page splits it: the amount, then what.
    assert (squirrel["shiny_amount"], squirrel["shiny_what"], squirrel["from"]) == (
        "+{", "Infinite Star Signs", "Green Mushroom")
    rows = expanded(tables["upgrades"])
    assert rows[0]["name"] == "Gene Splicing"
    assert (rows[0]["picture"], rows[0]["meal_unit"]) == ("Genetic Splicing Icon.png", "x Turkey of Thank")
    egg = next(one for one in rows if one["name"] == "Rarity of the Egg")
    assert egg["achievement_after"] == "x with the Gilded Shells achievement: Max "


def test_superbits_sit_in_pages_of_24_rows_of_6(cut_source: Source) -> None:
    found = superbits(cut_source)
    # 72 rows, the last three placeholders priced 2e150: 24, 24 and 21 drawn.
    assert len(found) == 69
    zero, twenty_fifth = found[0], found[24]
    assert (zero["page"], zero["row"], zero["column"], zero["cost"]) == (0, 0, 0, 1e9)
    assert (twenty_fifth["page"], twenty_fifth["row"], twenty_fifth["column"]) == (1, 0, 0)


def test_a_superbits_running_total_is_cut() -> None:
    assert superbit_text("x1.03₣ per Achievement you've unlocked (}).   Total bonus: x{₣") ==\
        "x1.03₣ per Achievement you've unlocked ."


def test_palette_rows_alternate_seven_and_eight(cut_source: Source) -> None:
    found: list[dict[str, Any]] = palette(cut_source)
    assert len(found) == 37
    by_row: dict[int, int] = {}
    for one in found:
        by_row[one["row"]] = by_row.get(one["row"], 0) + 1
    assert [by_row[row] for row in sorted(by_row)][:4] == [7, 8, 7, 8]
    neon = next(one for one in found if one["name"] == "Neon Tree")
    assert neon["text"] == "+{80 × level ÷ (25 + level)}% Palette Luck"
    # The game levels up by the table's 1.30 less 0.05, not by 1.30.
    assert neon["levelUpScale"] == pytest.approx(1.25)


def test_dungeon_ranks_run_to_the_last_icon(cut_source: Source) -> None:
    rows = expanded(json.loads(Dungeons(cut_source, cut_source.version.version).page().text)["_tables"]["ranks"])
    icons = [one["icon"] for row in rows for one in row["icons"]]
    # Ten to a row from rank 0, which has none; ranks 72 to 79 share rank 71's picture.
    assert (icons[0], icons[1], icons[90], icons[75]) == (None, "Dung Rank1", "Dung Rank90", "Dung Rank71")
    assert [one["tens"] for one in rows] == [str(tens) for tens in range(0, 91, 10)]


def test_dungeon_passives_reach_their_most_level(cut_source: Source) -> None:
    # The game buys a Dungeon passive level under 100 and a Flurbo one under 50
    # (`dungeon_passive_caps`); at the most level the values are the screen's.
    rows = expanded(json.loads(Dungeons(cut_source, cut_source.version.version).page().text)["_tables"]["passives"])
    dungeon = [one for one in rows if one["source"] == "Dungeon"]
    flurbo = [one for one in rows if one["source"] == "Flurbo"]
    assert (dungeon[0]["max_level"], flurbo[0]["max_level"]) == (100, 50)
    assert (dungeon[0]["most_head"], flurbo[0]["most_head"]) == ("At Level 100", "At Level 50")
    total = dungeon[3]
    assert (total["name"], total["unit"], total["curve"], total["most"]) == (
        "Total Dmg", "%", {"kind": "decay", "x1": 250, "x2": 100}, 125)
    assert [one["most"] for one in dungeon] == [100, 100, 50, 125, 25, 35, 25, 75]
    assert flurbo[0]["most"] == 19.2
