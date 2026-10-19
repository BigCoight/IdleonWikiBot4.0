"""World 4's data pages (batch 6 of W6): each built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import expanded
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects import cooking
from idleonwikibot.subjects.breeding import Breeding
from idleonwikibot.subjects.laboratory import Laboratory, both
from idleonwikibot.subjects.the_rift import TheRift, task


def test_cooking_is_declared_once() -> None:
    assert data_pages.declared().count(cooking.Cooking) == 1


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    payload: dict[str, Any] = json.loads(
        builder(Source.for_version(version), "1.22").text
    )
    return payload


def test_cooking_on_build_122(extracted: Callable[[str], Version]) -> None:
    source = Source.for_version(extracted("1.22"))
    meals = cooking._meals(source)
    assert len(meals) == 74
    assert (meals[0]["name"], meals[0]["per_level"]) == ("Turkey of Thank", 2.0)
    levels = cooking._meal_levels(source)
    # Level 1 to 2 costs 15, then 27.04: the running total is 42.04.
    assert [one["level"] for one in levels[:2]] == [1, 2]
    assert levels[1]["total"] == pytest.approx(42.04)
    assert levels[-1]["level"] == 159
    # The meal levels' board: level 1 costs nothing, and a plate's row is ten to a row.
    plates = cooking.Cooking(source, "1.22").plate_rows()
    assert (plates[0]["cost"], plates[11]["row"], plates[11]["column"]) == (None, 1, 1)


def _laboratory(version: Version) -> dict[str, Any]:
    payload: dict[str, Any] = json.loads(Laboratory(Source.for_version(version), "1.22").page().text)
    return payload


def test_laboratory_on_build_122(extracted: Callable[[str], Version]) -> None:
    nodes = _laboratory(extracted("1.22"))["_tables"]["nodes"]["rows"]
    assert len(nodes) == 18
    # Other pages link to a node by its anchor (the wiki writes its spaces as underscores).
    assert (nodes[0]["name"], nodes[0]["anchor"]) == ("Animal Farm", 'id="Animal Farm"')


def test_breeding_on_build_122(extracted: Callable[[str], Version]) -> None:
    tables = json.loads(Breeding(Source.for_version(extracted("1.22")), "1.22").page().text)["_tables"]
    assert [len(tables[k]["rows"]) for k in ("genetics", "territories", "arena")] == [34, 26, 16]
    # The round each Arena bonus unlocks at is the game's RANDOlist entry.
    assert [one["round"] for one in tables["arena"]["rows"]][:4] == [2, 5, 8, 12]
    # Column 2 of a gene is its ability's cooldown: the Fighter's is 5. The type is
    # the game's (Red); Module:Breeding names it.
    genes = expanded(tables["genetics"])
    assert (genes[0]["name"], genes[0]["cooldown"], genes[0]["type"]) == ("Fighter", 5, "Red")
    # The game's placeholder battle, BRuh (Filler between its name and its
    # enemies), is left out of the territory tables.
    assert "BRuh" not in [one["group"] for one in tables["territories"]["rows"]]
    assert tables["territories"]["rows"][14]["group"] == "The Blue Jeans Group"


def test_breeding_draws_its_eggs_hearts_shiny_levels_and_arena_waves(extracted: Callable[[str], Version]) -> None:
    tables = json.loads(Breeding(Source.for_version(extracted("1.22")), "1.22").page().text)["_tables"]
    # 3rdMulti: 1 + .25 * rarity ** 1.4 + (rarity / 3) ** 6; the wiki rounded these (Normal 1x, Godshard 2438x).
    # Module:Breeding writes them as the wiki did: 1.25x, 1,379x, 2,438x.
    eggs = expanded(tables["eggs"])
    assert eggs[0]["nextPet"] == pytest.approx(1.2513717, rel=1e-6)
    assert (round(eggs[9]["nextPet"]), round(eggs[10]["nextPet"])) == (1379, 2438)
    assert (eggs[0]["rankUp"], eggs[0]["picture"]) == (pytest.approx(0.09), "Egg_Rarity_1.png")
    assert [one["heart"] for one in tables["hearts"]["rows"]] == list(range(1, 11))
    shiny = tables["shinyLevels"]["rows"]
    assert (shiny[0]["level"], shiny[0]["days"]) == (1, 0)
    assert (shiny[-1]["level"], shiny[-1]["days"]) == (20, 2681786)
    waves = tables["arenaWaves"]["rows"]
    assert len(waves) == 50
    assert waves[0]["enemies"] == ["Dig Doug", "Dig Doug", "Dig Doug"]
    # The arena's own health rule: wave 1 is 273 in cycle 0, where the wiki wrote 225.
    assert round(waves[0]["health"][0]) == 273


def test_the_rift_on_build_122(extracted: Callable[[str], Version]) -> None:
    tables = json.loads(TheRift(Source.for_version(extracted("1.22")), "1.22").page().text)["_tables"]
    challenges = tables["challenges"]["rows"]
    # Levels 1 to 65 set a task; level 66's task has no progress mark and ends the Rift.
    assert len(challenges) == 66
    # 5,000,000 at level 1, then 1.112 times that at level 2 (the wiki's 5,560,000).
    assert [round(one["health"]) for one in challenges[:2]] == [5_000_000, 5_560_000]
    assert challenges[0]["monster"] == "Slime"
    # The sentence reporting the player's progress is left out; a long count is grouped.
    assert all("{" not in one["task_text"] and one["task_text"].endswith((".", "!")) for one in challenges)
    assert task("Kill 200000 monsters. You have killed { so far.") == "Kill 200,000 monsters."
    bonuses = tables["bonuses"]["rows"]
    # Bonus n opens once Rift[0] reaches 5n: level 5n + 1.
    assert [one["opens_at"] for one in bonuses[:3]] == [6, 11, 16]
    assert bonuses[2]["name"] == "Skill Mastery" and bonuses[2]["description"] is None
    assert bonuses[0]["description"].startswith("The trapper drone in World 3")


def test_the_laboratory_draws_its_jewels_and_chips(extracted: Callable[[str], Version]) -> None:
    tables = _laboratory(extracted("1.22"))["_tables"]
    jewels = {one["name"]: one for one in tables["jewels"]["rows"]}
    assert tables["jewels"]["values"]["effect_head"] == "Effect (Base/Spelunker Obol Node)"
    # Each jewel is multiplied by the Spelunker Obol's 1.5 when connected; Pure Opal Navette is not.
    assert "(1.5x/2.25x)" in jewels["Amethyst Rhinestone"]["effect_text"]
    assert both("+{% damage", 4, 4) == "+(4%/4%) damage" and both("1.}x speed", 10, 15) == "(1.10x/1.15x) speed"
    # Spice 14 is foraged by the Blue Jeans Group: the territory list's fifteenth row is the pet arena's.
    assert jewels["Emerald Pyramite"]["spice_territory"] == "The Blue Jeans Group"
    assert len(tables["chips"]["rows"]) == 22


def test_the_mainframe_board_places_every_node_and_jewel(extracted: Callable[[str], Version]) -> None:
    # The board is drawn by the module, from the values it reads.
    board = _laboratory(extracted("1.22"))["_tables"]["board"]["values"]
    assert (len(board["nodes"]), len(board["jewels"])) == (18, 24)
    # Positions are icon centres from the background's corner, attached 58 px down the screen.
    amethyst = board["jewels"][0]
    assert (amethyst["x"], amethyst["y"]) == (76, 134 - 58)
    # Fixed ranges: Pyrite Rhombol and Pure Opal Navette 80, the Tesseract jewels 100; others 80 with no bonus.
    fixed = {one["name"]: one["range"] for one in board["jewels"] if one["fixed"]}
    assert fixed == {"Pyrite Rhombol": 80, "Pure Opal Navette": 80, "Deadly Wrath Jewel": 100,
                     "North Winds Jewel": 100, "Eternal Energy Jewel": 100}
    assert board["ring"] == {"jewel": "Sapphire Rhombol", "radius": 150, "width": 3, "colour": "#0099cc"}
    assert (board["width"], board["height"]) == (2100, 416)


def test_no_bubble_left_behind_names_the_bubbles_it_levels(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.laboratory import Laboratory

    rows = {one["name"]: one for one in Laboratory(Source.for_version(extracted("1.22")), "1.22").node_rows()}
    node = rows["No Bubble Left Behind"]
    assert (node["bubbles_least"], node["bubbles_most"], node["least_level"], node["below_level"]) == (3, 10, 2, 10000)
    assert (node["first_bubbles"], node["wide_bubbles"], node["wide_chance"]) == (15, 30, 0.15)


CRUCIBLE_SCAN = (
    'q._customBlock_Calc=function(){for(a.engine.getGameAttribute("DNSM").h.CalcTalentMAP.h.arena=0;16>s&&(r=s++,'
    'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[89])>=c.asNumber('
    'a.engine.getGameAttribute("CustomLists").h.RANDOlist[53][r]));)x=r+1;'
    'if(a.engine.getGameAttribute("DNSM").h.CalcTalentMAP.h.arenaCruc=0,1==q._customBlock_MenagerieStuff("UnlockOwned",8,0))'
    'for(s=0;16>s&&(r=s++,c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[628])>=c.asNumber('
    'a.engine.getGameAttribute("CustomLists").h.RANDOlist[115][r]));)'
    'a.engine.getGameAttribute("DNSM").h.CalcTalentMAP.h.arenaCruc=r+1};'
).encode()


def test_the_crucible_rules_are_read_from_the_arena_scan() -> None:
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.facts.world4.crucible_rules import CRUCIBLE_RULES

    record = CRUCIBLE_RULES.read(parse(CRUCIBLE_SCAN).root_node, CRUCIBLE_SCAN)
    assert record == {"unlock": 8, "arena_list": 53, "crucible_list": 115}


def test_breeding_draws_the_crucible_bonuses_apart_from_the_arena_ones(extracted: Callable[[str], Version]) -> None:
    page = json.loads(Breeding(Source.for_version(extracted("1.23")), "1.23").page().text)
    tables = page["_tables"]
    assert [len(tables[name]["rows"]) for name in ("arena", "crucible")] == [16, 16]
    assert [one["round"] for one in tables["crucible"]["rows"]] == [
        5, 10, 15, 20, 25, 35, 50, 60, 70, 85, 100, 125, 150, 175, 200, 250,
    ]
    assert tables["arena"]["rows"][-1]["round"] == 200
    assert tables["crucible"]["values"]["unlock_text"] == "Unlock the Crucible Mode in the Breeding Arena"
    # A build before the Crucible Mode has none of it.
    before = json.loads(Breeding(Source.for_version(extracted("1.22")), "1.22").page().text)
    assert before["_tables"]["crucible"]["rows"] == [] and before["_tables"]["crucible"].get("values", {}) == {}
