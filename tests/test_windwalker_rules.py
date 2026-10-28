"""The Wind Walker's rules, read from the game's code.

The reader is checked on a snippet written the way the minified bundle writes
it; the data page on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_6.compass.windwalker_rules import WINDWALKER_RULES
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_6.compass import windwalker

LISTS = 'a.engine.getGameAttribute("CustomLists").h.'
MAP = f"c.asNumber({LISTS}Titans[0|t][2])"
LV = 'c.asNumber(a.engine.getGameAttribute("Compass")[0][0|t])'


def code(growth: str) -> bytes:
    hp = f'{LISTS}Titans[_][1]=""+(400+(123+2*Math.pow(_,3.5)+50*Math.pow(_,2))*Math.pow({growth},_))'
    weakness = (f'"TitanWeakness"==e)return 50>{MAP}?0:100>{MAP}?3:150>{MAP}?2:200>{MAP}?1:'
                f"c.asNumber({LISTS}Titans[0|t][11])%4;")
    screen = "".join(
        f'{at}==this._GenINFO[10][12]{"&&" if at == 3 else "?"}(e.setFont(c.getFont(1)),this._DT3="WEAK_TO_{name}")'
        f'{"" if at == 3 else ":"}'
        for at, name in enumerate(("FIRE", "WIND", "GRASS", "ICE"))
    )
    cost = (f'-1!=(""+h.string({LISTS}CompassUpg[0|t][10])).indexOf("Path")&&(e=a.engine.getGameAttribute("DNSM"),'
            f"i=(Math.pow(3*{LV},2)+12*{LV})*Math.pow(1.1,{LV}),e.h.X=i),"
            f'x=(Math.max(u.getServerVarLoad("DustCost"),6.2)*(1/2)*(c.asNumber({LISTS}CompassUpg[0|t][1])/2)*'
            f"Math.max(1,Math.pow(3.69-{LISTS}RANDOlist[Math.round(105+c.asNumber({LISTS}CompassUpg[0|t][10]))].length/27,1)))")
    return f"function f(e,t){{{hp};if({weakness}{screen};{cost}}}".encode()


def test_the_rules_are_read() -> None:
    source = code("2.4")
    record = table(WINDWALKER_RULES.read(parse(source).root_node, source))
    assert (record["hp_base"], record["hp_constant"], record["hp_growth"]) == (400.0, 123.0, 2.4)
    assert record["weakness_below"] == [
        {"below": 50.0, "element": 0}, {"below": 100.0, "element": 3},
        {"below": 150.0, "element": 2}, {"below": 200.0, "element": 1},
    ]
    assert record["elements"] == ["Fire", "Wind", "Grass", "Ice"]
    assert (record["surplus_column"], record["surplus_word"]) == (10, "Path")
    assert (record["dust_floor"], record["cost_divisor"], record["group_base"], record["group_list"]) == (
        6.2, 2.0, 3.69, 105)


def test_a_rule_of_another_shape_is_refused() -> None:
    source = code("_")
    with pytest.raises(FactNotFound):
        WINDWALKER_RULES.read(parse(source).root_node, source)


def test_draws_the_abominations_and_compass(cut: Callable[..., Version]) -> None:
    page = windwalker._lists(Source.for_version(cut()))
    first = page["abominations"][0]
    assert (first["name"], first["area"], first["hp"], first["weakness"], first["dust"]) == (
        "Mushgloom", "Spore Meadows", 523.0, "Fire", "Stardust")
    assert len(page["abominations"]) == 35
    slayers = [one for one in page["compass"] if one["group"] == "Abomination"]
    assert len(slayers) == 35
    pathfinder = next(one for one in page["compass"] if one["name"] == "Pathfinder")
    assert (pathfinder["cost"], pathfinder["costToMax"]) == (6.2, 6.2)


def test_reads_the_tempest_drops(cut: Callable[..., Version]) -> None:
    page = json.loads(windwalker.WindWalker(Source.for_version(build := cut()), build.version).page().text)
    drops = page["_tables"]["drops"]["values"]
    assert drops["chances"] == {"weapon": 0.000625, "ring": 0.0005, "stone": 0.0025, "novadust": 0.0001}
    worlds = {one["world"]: one["monsters"] for one in drops["worlds"]}
    mushroom = next(one for one in worlds["Blunder Hills"] if one["name"] == "Green Mushroom")
    # 5 coins: the first dust, (5 / 2) ** 0.9 of it; one in 5000 for a medallion on World 1.
    assert (mushroom["dust"]["name"], round(mushroom["dust"]["quantity"], 4)) == ("Stardust", round(2.5 ** 0.9, 4))
    assert mushroom["medallion"] == 1 / 5000
    assert "Baba Yaga" in {one["name"] for one in drops["unplaced"]}


def test_declares_each_compass_tab_its_path_first(cut: Callable[..., Version]) -> None:
    compass = json.loads(windwalker.WindWalker(Source.for_version(build := cut()), build.version).page().text)[
        "_tables"]["compass"]
    elemental = [one for one in expanded(compass) if one["group"] == "Elemental"]
    assert (elemental[0]["name"], elemental[0]["tab_caption"], elemental[0]["level_max"]) == (
        "Elemental Path", "Elemental Path", 24)
    # The wiki has no Abomination Slayer pictures; a shared picture is drawn where its file exists.
    slayer = next(one for one in expanded(compass) if one["group"] == "Abomination")
    assert slayer["picture_file"] is None
    assert {one["picture_check"] for one in expanded(compass)} == {"yes", "no"}
    # A one-level purchase keeps its price: no formula to price its levels by.
    assert all(one["cost_formula"] is None for one in expanded(compass) if one["max_shown"] == 1)
