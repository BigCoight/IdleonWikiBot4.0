"""World 7's declared subjects: each built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_1.orion.orion import Orion
from idleonwikibot.subjects.world_2.poppy.poppy import Poppy
from idleonwikibot.subjects.world_3.bubba.bubba import Bubba
from idleonwikibot.subjects.world_7.coral_reef.coral_reef import CoralReef
from idleonwikibot.subjects.world_7.legend_talents.legend_talents import LegendTalents
from idleonwikibot.subjects.world_7.minehead.minehead import Minehead
from idleonwikibot.subjects.world_7.research.research import Research
from idleonwikibot.subjects.world_7.the_button.button import Button
from idleonwikibot.subjects.world_7.the_clamworks.clamworks import Clamworks
from idleonwikibot.subjects.world_7.zenith_market.zenith_market import ZenithMarket

#: World 7's subjects declared as classes, found by discovery rather than listed.
DECLARED = [ZenithMarket, Research, Bubba, Orion, Poppy, Minehead, Clamworks, LegendTalents, Button, CoralReef]


@pytest.mark.parametrize("subject", DECLARED, ids=lambda s: s.__name__)
def test_each_declared_subject_is_found_once(subject: type[Subject]) -> None:
    assert data_pages.declared().count(subject) == 1


def _declared(subject: type[Subject], version: Version) -> dict[str, Any]:
    payload: dict[str, Any] = json.loads(subject(Source.for_version(version), version.version).page().text)
    return payload


def test_holds_the_rows_the_wiki_tables_draw(cut: Callable[..., Version]) -> None:
    version = cut(0)
    seal = _declared(Bubba, version)["_tables"]
    assert [len(expanded(seal[k])) for k in ("upgrades", "gifts", "bonuses")] == [28, 6, 7]
    # The upgrades the screen draws a discount for, from the game's code.
    upgrades = expanded(seal["upgrades"])
    assert [at for at, one in enumerate(upgrades) if one.get("dollar") == "discount"] == [4, 18, 26]
    pond = _declared(Poppy, version)["_tables"]
    assert (len(expanded(pond["upgrades"])), len(expanded(pond["tarUpgrades"]))) == (12, 8)
    owl = _declared(Orion, version)["_tables"]
    upgrades = expanded(owl["upgrades"])
    assert len(upgrades) == 9
    # The screen's own per-level fills, its discount and its restart multiplier.
    assert [one["fill_per_level"] for one in upgrades[:4]] == [1, 0, 5, 10]
    assert (upgrades[0]["discount_per_level"], upgrades[0]["restart"]) == (10, "{3^(resets + 1)}")
    # The bonuses and the rewards are the code's: the live tables' figures.
    bonuses = expanded(owl["bonuses"])
    assert [(one["bonus"], one["amount"]) for one in bonuses][:2] == [("+{% Class XP", 5), ("+{ Base DMG", 10)]
    assert [one["amount"] for one in expanded(pond["bonuses"])] == [3, 3, 5, 2, 2, 0.5, 3]
    assert (len(expanded(owl["megas"])), len(expanded(pond["megas"]))) == (10, 12)
    assert expanded(owl["megas"])[0]["name"] == "Maple Megafeather"
    assert (expanded(owl["megas"])[-1]["repeat_first"], expanded(pond["megas"])[-1]["repeat_first"]) == (6, 3.5)
    mine = _declared(Minehead, version)["_tables"]["upgrades"]["rows"]
    assert len(mine) == 30
    # The Research level each upgrade needs is the game's UpgLvREQ.
    assert [one["research"] for one in mine[:4]] == [1, 4, 7, 11]
    reef = _declared(CoralReef, version)
    # The game writes a fish's POW as a mantissa and a power of ten: 5 x 10^3.
    assert [one["pow"] for one in expanded(reef["_tables"]["fish"])][:2] == [5000, 900000]
    talents = _declared(LegendTalents, version)["_tables"]["talents"]["rows"]
    assert len(talents) == 40
    # Listed in the screen's order (Spelunky[26]), which the wiki's pictures follow.
    assert [(one["name"], one["image_file"]) for one in talents[:2]] == [
        ("Super Talent Points", "Legend Talent 1.png"), ("Super Duper Talents", "Legend Talent 2.png")]
    # Research Grid L6, Legendary Red Fever, raises Superb Gallerium by its level, to +3.
    raised = {one["name"]: one for one in talents if one.get("raised_by")}
    assert len(raised) == 20
    # Its anchor is the square's place among the grid's drawn squares, as the Research page numbers them.
    superb = raised["Superb Gallerium"]
    assert superb["raised_by"] == [{"name": "Research Grid L6", "link": "Research#research-grid-37"}]
    assert (superb["raised_link"], superb["raised_extra"]) == ("Research#research-grid-37", "(+3)")
    assert superb["raised_hover"] == "Up to +3 from Research Grid L6 (Legendary Red Fever, +1 per level, max level 3)"
    assert raised["Whats in your Jar?"]["raised_link"] == "Research#research-grid-45"
    assert len(_declared(ZenithMarket, version)["_tables"]["purchases"]["rows"]) == 11
    # The game's nine promotions, then each further one to 15.
    assert len(_declared(Clamworks, version)["_tables"]["promotions"]["rows"]) == 15
    lab = _declared(Research, version)["_tables"]
    assert [len(expanded(lab[k])) for k in ("observations", "postyNotes", "shapes")] == [43, 14, 10]



def test_world_7s_hand_written_tables_are_drawn_from_the_game(cut: Callable[..., Version]) -> None:
    version = cut(0)
    mine = _declared(Minehead, version)["_tables"]["opponents"]
    assert len(expanded(mine)) == 32
    first = expanded(mine)[0]
    assert (first["intro"], first["hit_points"], first["depth_charges"]) == (
        "Your first opponent the honorable Bronzehead", 5, 1)
    # The second Brainhead's picture is numbered: two opponents share the name.
    assert expanded(mine)[21]["picture_file"] == "minehead Brainhead 2.png"
    # Super Bit 66, the Equinox cloud 41, Jade Emporium 45: one depth charge each.
    footer = mine["values"]["footer"]
    assert [system in footer for system in ("(Super Bit)", "(Equinox cloud)", "(Jade Emporium)")] == [True] * 3
    seal = _declared(Bubba, version)["_tables"]
    assert [one["name"] for one in expanded(seal["megaflesh"])][:2] == ["GLAZED HAM", "MUTTON CHOP"]
    clams = _declared(Clamworks, version)["_tables"]["upgrades"]["rows"]
    assert [one["name"] for one in clams][:2] == ["PEARL VALUE", "CLAM COMRADES"]
    # The corals are drawn by the module, from the table it reads.
    corals = expanded(_declared(CoralReef, version)["_tables"]["corals"])
    # The game's two placeholders (Orange..., Blue...) are left out.
    assert [one["index"] for one in corals] == [0, 2, 3, 4]
    by = {one["index"]: one for one in corals}
    assert by[4]["perLevel"] == {"{": 3}
    assert by[3]["levels"][10] == {"level": 11, "upgrade": "True Battering"}
    assert [one["bonus"] for one in by[2]["levels"]][:2] == ["}x Bones", "}x Villager EXP"]


def test_the_buttons_page_holds_every_press(cut: Callable[..., Version]) -> None:
    presses = expanded(_declared(Button, cut(0))["_tables"]["presses"])
    assert len(presses) == 500
    # The requirement as the panel rounds it, which the wiki's press 42 shows.
    assert presses[41]["requirement"] == 104_217
    # The glyphs and line breaks of the panel's names are not a table's; a
    # multiplier's head is drawn +N×, a sum's around its figure.
    by_bonus = {one["bonus"]: one for one in presses}
    assert [by_bonus[at]["bonus_name"] for at in range(4)] == ["Res. XP", "Minehead", "Sushi", "Arti. Odds"]
    assert (by_bonus[0]["head_before"], by_bonus[0]["head_after"]) == ("+", "×")
    assert (by_bonus[8]["head_before"], by_bonus[8]["head_after"]) == ("+", "%")


def test_fills_each_corals_marks_as_curves(cut: Callable[..., Version]) -> None:
    page = _declared(CoralReef, cut(0))
    corals = {one["index"]: one for one in expanded(page["_tables"]["corals"])}
    # Brain Coral's { is the coral's own 10 a level; the Clamworks, Minehead and
    # Meritocracy shares the game adds read a save and are left out.
    assert corals[0]["fills"]["{"] == {"kind": "add", "per": 10}
    # The Gallery coral's } is a step, one slot every four levels.
    assert corals[4]["fills"]["}"] == {"kind": "ceil", "per": 1, "every": 4}
    kid = {one["number"] - 1: one for one in expanded(page["_tables"]["kid"])}
    assert kid[2]["curve"] == {"kind": "decay", "x1": 20, "x2": 25}


def test_a_legend_talent_lists_every_source_of_its_extra_levels(cut: Callable[..., Version]) -> None:
    talents = _declared(LegendTalents, cut(1))["_tables"]["talents"]["rows"]
    by_name = {one["name"]: one for one in talents}
    # Big Sig Fig gains 3 from Research Grid M6 and 3 from the Menagerie unlock, 6 in all.
    sources = by_name["Big Sig Fig"]
    assert [one["name"] for one in sources["raised_by"]] == ["Research Grid M6", "the Luminous Menagerie"]
    assert sources["raised_extra"] == "(+6)"
    assert "from the Luminous Menagerie unlock" in sources["raised_hover"]
    # A talent only the Menagerie raises names it alone; one nothing raises names none.
    assert [len(one.get("raised_by", [])) for one in talents].count(2) == 4
    assert all(one.get("raised_by") for one in talents if one.get("raised_extra"))


def test_the_reefs_fish_are_listed_by_the_pow_they_need(cut: Callable[..., Version]) -> None:
    fish = expanded(_declared(CoralReef, cut(1))["_tables"]["fish"])
    # Sorted from the least POW, and every fish with a picture the wiki has a file for.
    assert [one["pow"] for one in fish] == sorted(one["pow"] for one in fish)
    assert [one["index"] for one in fish] == [0, 3, 2, 4, 1]
    molten = fish[-1]
    assert (molten["place"], molten["image_file"], molten["coral_file"]) == (
        "Molten Edge", "Coral Fishy Orange.gif", "Carnation Coral.png")
