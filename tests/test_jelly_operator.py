"""The Jelly Operator: its code facts, repositories and data page.

The readers are checked on snippets written the way the minified bundle writes
them; the repositories on literal sections; the data page on build 1.22, whose
expected values were computed by hand from the game's rules.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from pydantic import BaseModel

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.facts.shapes.values import entries, table
from idleonwikibot.facts.world_7.jelly_operation.jelly_rules import JELLY_RULES
from idleonwikibot.facts.world_7.jelly_operation.jelly_screen import JELLY_SCREEN
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.jelly_operation.jelly_cell_repo import (
    SHAPES,
    JellyCellRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_obstruction_repo import (
    NAMES,
    JellyObstructionRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_rules_facts import JellyRulesFacts
from idleonwikibot.subjects.world_7.jelly_operation import jelly_operator

JO = "q._customBlock_JellyOperation"
DNSM = 'a.engine.getGameAttribute("DNSM")'
RESEARCH = 'a.engine.getGameAttribute("Research")'
LISTS = 'a.engine.getGameAttribute("CustomLists").h.'


def qty(row: int) -> str:
    return f'{JO}("UpgradeQTY",{row},0)'


def rules_code(hp_first: str = "100 200 400 1000 2000 4000 6000 10000 15000 30000 50000 100000") -> bytes:
    owned = "+(".join(qty(row) for row in range(8)) + ")" * 7
    rules = [
        '"UpgLvREQ"==e)return 15+(2*t+(Math.floor(t/15)+-1*Math.floor(t/11)))',
        f'"UpgCost"==e)return {DNSM}.h.JellzUpgCostDN=1,0==t?0:Math.max(.1,c.asNumber({DNSM}.h.JellzUpgCostDN))'
        "*(1+t/7)*(6+5*t+Math.pow(Math.max(0,t),2))*Math.pow(1.4+Math.max(0,t-3)/30,Math.max(0,t-4))"
        f"*Math.pow(1.3,Math.max(0,t-20))*(1/(1+{qty(34)}/100))*Math.pow(2,3)",
        f'"UnitsOwned"==e)return Math.round(Math.min(8,{owned}))',
        f'"CellExpREQ"==e)return 20*Math.pow(1.3,c.asNumber({RESEARCH}[16][0|t]))',
        f'"BossHP"==e)return 12>t?c.asNumber("{hp_first}".split(" ")[0|t]):1e5*Math.pow(1.65,t-11)'
        "*(1+.9*Math.floor((t+-11)/12))",
        '"BossTime"==e)return 30+5*Math.floor(t/12)',
        '"BossAtkCD"==e)return Math.max(10,120-20*Math.floor(t/6))',
        f'"MainAtkCD"==e)return i={DNSM},s=1.5*c.asNumber("145 60 400".split(" ")[0|t]),i.h.JelBaseCD=s,x',
        f'"MainAtkDMG"==e)return i={DNSM},s=c.asNumber("1 1.2 12".split(" ")[0|t]),i.h.JelBaseCD=s,5*{DNSM}.h.JelBaseCD'
        f"*(1+c.asNumber({RESEARCH}[16][0|t])*(1+{qty(17)})/100)",
        f'"FEVERunlocked"==e)return 1<={qty(16)}?1:0',
        '"OrganelleSPD"==e)return D.contains(x,t)||99==i?1.5+Math.min(.25,y):1',
        f'"VirusesAllowed"==e)return Math.round(1+{qty(15)})',
        f'"RoidMulti"==e)return 1+(50+{qty(29)})/100',
    ]
    return ("function f(e,t,i){" + "".join(f"if({one};" for one in rules) + "}").encode()


def test_the_rules_are_read() -> None:
    source = rules_code()
    record = table(JELLY_RULES.read(parse(source).root_node, source))
    assert (record["research_base"], record["research_step"], record["research_every"],
            record["research_less_every"]) == (15, 2, 15, 11)
    assert (record["cost_floor"], record["cost_position_divisor"], record["cost_growth_base"],
            record["cost_late_from"], record["discount_upgrade"]) == (0.1, 7, 1.4, 20, 34)
    assert entries(record, "hp_listed")[-1] == 100000 and record["hp_base"] == 100000
    assert (record["cooldowns"], record["damages"], record["damage_scale"]) == ([145, 60, 400], [1, 1.2, 12], 5)
    assert record["cultivation_upgrades"] == list(range(8))
    assert (record["fever_upgrade"], record["viruses_upgrade"], record["steroid_upgrade"],
            record["level_damage_upgrade"]) == (16, 15, 29, 17)


def test_a_boss_hp_list_of_another_length_is_refused() -> None:
    # The list answers for the first `12>t` obstructions; a list of another
    # length would put the formula's HP on a listed obstruction or the reverse.
    source = rules_code("100 200")
    with pytest.raises(FactNotFound):
        JELLY_RULES.read(parse(source).root_node, source)


def screen_code(names: str = "Amoeba Plasmid Ribosome") -> bytes:
    fever = '.split(" ")[0|c.asNumber(a.engine.getGameAttribute("Research")[7][13])]'
    parts = [
        f'this._DT1=""+"{names}".split(" ")[0|this._DN1],1e6>{JO}("MainAtkCD",this._DN1,0)?x=1:x=2',
        f'this._DT2=""+("_,Boosts_by_"+{JO}("OrganelleSPD",0,99)+"x,Takes_Aggro").split(",")[0|this._DN1]',
        'this._DT1=""+"+10%_All_DMG +15%_All_SPD".split(" ")[0|this._DN1],this._DT1="PASSIVE;"+this._DT1',
        f'this._DT1=""+"COLD RASH"{fever},e.drawString(this._DT1,915,239)',
        f'this._DT1=""+"{{1.01x_DMG|every_second 2.00x_DMG"{fever},this._DL2=this._DT1.split("|")',
    ]
    return ("function g(){" + ";".join(parts) + "}").encode()


def test_the_screen_lists_are_read() -> None:
    source = screen_code()
    record = table(JELLY_SCREEN.read(parse(source).root_node, source))
    assert record["cell_names"] == ["Amoeba", "Plasmid", "Ribosome"]
    assert record["cell_specials"] == ["_", "Boosts_by_{x", "Takes_Aggro"]
    assert record["cell_passives"] == ["+10%_All_DMG", "+15%_All_SPD"]
    assert record["fever_names"] == ["COLD", "RASH"]
    assert record["fever_effects"] == [["{1.01x_DMG", "every_second"], ["2.00x_DMG"]]


def test_specials_out_of_step_with_the_names_are_refused() -> None:
    # A special list one short would give every later cell the next one's.
    source = screen_code("Amoeba Plasmid Ribosome Organelle")
    with pytest.raises(FactNotFound):
        JELLY_SCREEN.read(parse(source).root_node, source)


BuildVersion = Callable[[dict[str, Any]], Version]


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    def make(sections: dict[str, Any]) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        for name, payload in sections.items():
            directory.joinpath(f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")
        return Version("1.00", tmp_path)

    return make


def test_obstruction_lists_out_of_step_are_read_only_where_all_reach(build: BuildVersion) -> None:
    research: list[Any] = [[]] * NAMES + [["Longbone", "Jawbone"], ["}x_EXP", "+{_PTS"], ["50"]]
    version = build({"Research": research})
    found = JellyObstructionRepo.load(version)
    assert [str(one.name) for one in found.as_list] == ["Longbone"]
    assert any("only the first 1" in problem for problem in version.warnings)


def _whole(model: type[BaseModel], given: dict[str, Any]) -> dict[str, Any]:
    """A record of ``model`` with the fields a test states, and an empty value for
    every other field the model requires: a record that does not fit its model
    is refused before a repository reads it."""
    empty: dict[str, Any] = {
        name: [] if "list" in str(field.annotation) else 0
        for name, field in model.model_fields.items()
        if field.is_required()
    }
    return {**empty, **given}


def test_a_cell_past_the_owned_cap_is_kept_and_marked(build: BuildVersion) -> None:
    rules = _whole(JELLY_RULES.gives, {"damage_scale": 5, "damages": [1, 2], "cooldown_scale": 1.5,
                                       "cooldowns": [10, 20], "cells_most": 1})
    screen = _whole(JELLY_SCREEN.gives, {"cell_names": ["Amoeba", "Bruhollio"], "cell_specials": ["_", "_"],
                                         "cell_passives": ["None"]})
    research: list[Any] = [[]] * SHAPES + [["0", "0,1,18"]]
    version = build({"_customblocks": {"jelly_rules": rules, "jelly_screen": screen}, "Research": research})
    cells = JellyCellRepo.load(version).as_list
    assert [(one.damage, one.attack_frames, one.size, one.obtainable) for one in cells] == [
        (5, 15, 1, True), (10, 30, 3, False)]
    # The passive list stops short of the names: the cell past it has none.
    assert str(cells[1].passive) == ""


@pytest.fixture(scope="module")
def page(cut: Callable[..., Version]) -> dict[str, Any]:
    source = Source.for_version(cut())
    rules = source.repo(JellyRulesFacts).row()
    if rules is None:
        pytest.skip("1.22's sections were extracted before the Jelly facts existed")
    return {"upgrades": jelly_operator.upgrade_rows(source, rules),
            "obstructions": jelly_operator.obstruction_rows(source, rules),
            "cells": jelly_operator.cell_rows(source, rules), "cellLevels": jelly_operator.cell_level_rows(rules)}


def test_upgrades(page: dict[str, Any]) -> None:
    upgrades = page["upgrades"]
    assert len(upgrades) == 40
    first, second = upgrades[0], upgrades[1]
    assert (first["name"], first["firstCost"], first["researchLevel"], first["cell"]) == (
        "Amoeba Cell Cultivation", "0", 15, "Amoeba")
    # (1 + 1/7) * (6 + 5 + 1) * 1 = 13.714...: position 1, a base of 0 read as 1.
    assert (second["name"], second["firstCost"], second["costToMax"], second["researchLevel"]) == (
        "Bloodcell Coagulation", "13.71", None, 17)
    rift = upgrades[-1]
    assert (rift["name"], rift["maxLevel"], rift["firstCost"]) == ("Rift Guy's Upgrade", 0, None)
    viral = next(one for one in upgrades if one["name"] == "Viral Injection")
    # The screen's own expression, run: 1 + UpgradeQTY(15), the cap on Virus cells.
    assert viral["dollarCurve"].published() == {"kind": "add", "per": 1, "base": 1}
    slots = next(one for one in upgrades if one["name"] == "Slot Unlocking")
    assert slots["dollarReadsSave"] is True
    assert [level["marks"]["$"] for level in viral["levels"]] == ["2", "3", "4", "5"]


def test_feverizer_tiers(page: dict[str, Any]) -> None:
    fever = next(one for one in page["upgrades"] if one["name"] == "Feverizer")
    assert [level["fever"]["name"] for level in fever["levels"]] == [
        "COLD", "RASH", "SEPSIS", "NAUSEA", "RABIES", "PLAGUE"]
    assert fever["levels"][0]["fever"]["effect"] == ["1.01x DMG", "every second"]
    # Position 18, base .04 over the 0.1 floor, growth 250.
    assert float(fever["levels"][0]["cost"]) == pytest.approx(1.199e6, rel=1e-3)
    assert float(fever["levels"][1]["cost"]) == pytest.approx(2.996e8, rel=1e-3)
    tiered = [one["name"] for one in page["upgrades"] if "levels" in one]
    assert len(tiered) == 9


def test_obstructions(page: dict[str, Any]) -> None:
    rows = page["obstructions"]
    assert len(rows) == 72
    first, last = rows[0], rows[-1]
    assert (first["name"], first["hp"], first["seconds"], first["killEvery"]) == ("Longbone", 100, 30, 2)
    assert first["bonus"] == "1.50x multiplier to Research EXP gain @ Also, +2 Jelly Operator slots!"
    # 1e5 * 1.65^12 * (1 + 0.9 * 1): the thirteenth past the list, one tier in.
    assert rows[23]["hp"] == pytest.approx(7.737e7, rel=1e-3)
    assert (last["name"], last["seconds"], last["bonus"]) == ("Centurion Helmet", 55, None)
    assert sum(1 for one in rows if one["bonus"] is None) == 8


def test_cells_and_levels(page: dict[str, Any]) -> None:
    cells = page["cells"]
    assert [one["name"] for one in cells] == [
        "Amoeba", "Plasmid", "Ribosome", "Organelle", "Immunoid", "Virus", "Mitochondria", "Gigacyst"]
    amoeba, organelle = cells[0], cells[3]
    assert (amoeba["upgrade"], amoeba["damage"], amoeba["attackEvery"], amoeba["passive"]) == (
        "Amoeba Cell Cultivation", 5, 3.625, "+10% All DMG")
    assert (organelle["slots"], organelle["dps"], organelle["special"]) == (
        5, 7.5, "Boosts SPD of Adjacent Cells by 1.5x")
    levels = {one["level"]: one for one in page["cellLevels"]}
    assert (levels[0]["expToNext"], levels[1]["expToNext"], levels[1]["expFromZero"]) == (20, 26, 20)
    assert levels[10]["damageBonus"] == 10


def test_declares_each_upgrade_s_levels_under_its_heading(cut: Callable[..., Version]) -> None:
    built = json.loads(jelly_operator.JellyOperator(Source.for_version(build := cut()), build.version).page().text)
    if not built["_tables"]["upgrades"]["rows"]:
        pytest.skip("1.22's sections were extracted before the Jelly facts existed")
    # Each level names its upgrade, which Module:JellyOperator heads each section with.
    tiers = built["_tables"]["tiers"]
    cold = next(one for one in expanded(tiers) if one["key"] == "Feverizer 1")
    assert (cold["upgrade"], cold["fever_name"], cold["fever_effect"]) == ("Feverizer", "COLD", "1.01x DMG every second")
    # The cell levels' box: the build's own formulas, published as the table's values.
    assert set(built["_tables"]["cellLevels"]["values"]) == {"exp_to_next_lv", "exp_from_lv_0", "damage_bonus"}
