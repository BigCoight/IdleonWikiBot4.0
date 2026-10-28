"""The Coral Kid's and Dancing Coral's rules, read from the game's code.

The reader is checked on a snippet written the way the minified bundle writes
it; the data page on build 1.22.
"""

from __future__ import annotations

import json
import math
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import entries, table
from idleonwikibot.facts.world_7.coral_reef.coral_rules import CORAL_RULES
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_7.coral_reef.coral_reef import CoralReef

LV = 'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[Math.round(427+t)])'
NEW = 'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[Math.round(t-6+616)])'
SPEND = 'a.engine.getGameAttribute("Divinity")[24]'


def level(at: int) -> str:
    return f'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[{at}])'


def code(fifth: str) -> bytes:
    """The rules as 1.23 writes them: twelve upgrades, the last six read from places of their own."""
    bonuses = (
        f"0==t?10*{LV}:1==t?Math.round(2*{LV}):2==t?{LV}/(25+{LV})*20:3==t?Math.round({LV}):4==t?Math.round(2*{LV}):"
        f"5==t?{fifth}:6==t?Math.round(100*{level(616)}):7==t?Math.round(10*{level(617)}):"
        f"8==t?Math.round(50*{level(618)}):9==t?Math.round(125*{level(619)}/({level(619)}+100)):"
        f"10==t?Math.round(5*{level(620)}):11==t?Math.round({level(621)}):0"
    )
    rules = (
        f'if("CoralKidUpgCost"==e)return 1==t?1e7*Math.pow(6,t)*Math.pow(1.25,{LV}):6>t?1e7*Math.pow(6,t)*Math.pow(1.1,{LV})'
        f":10==t||11==t?Math.pow(5+2*(t-6),t-6)*Math.pow(1.85,{NEW}):Math.pow(7+2*(t-6),t-6)*Math.pow(1.13,{NEW});"
        f'if("CoralKidUpgBonus"==e)return {bonuses};'
        'if("DancingCoralBonus"==e)return 999==i?x:m._customBlock_Thingies("DancingCoralBonus",t,999)*Math.max(0,'
        'c.asNumber(a.engine.getGameAttribute("TowerInfo")[Math.round(18+t)])-200);return 0'
    )
    screen = (
        'this._GenINFO[118]="0,600,900,1200,1500,1750,500,3000,5000,8000,10000,12000,15000,20000",this._DivPTS=0;'
        f'if(2e7<=c.asNumber({SPEND}))if({SPEND}=c.asNumber({SPEND})-2e7,.1>c.randomFloat())x=1;'
        'y=18<=i&&c.asNumber(a.engine.getGameAttribute("Spelunk")[4][6])>i-18?Math.round(k(5)+100+j):0;'
        'this._DT1="Reef_Coral;Vibrant_Coral;",this._DT1="BUY_DANCE_FOR_"+n;'
    )
    return f"q._customBlock_Thingies=function(e,t,i){{{rules}}};function g(){{{screen}}}".encode()


def test_the_rules_are_read() -> None:
    source = code(f"{LV}/(40+{LV})*100")
    record = table(CORAL_RULES.read(parse(source).root_node, source))
    assert record["kid_level_growth"] == [1.1, 1.25, 1.1, 1.1, 1.1, 1.1, 1.13, 1.13, 1.13, 1.13, 1.85, 1.85]
    assert record["kid_cost_bases"] == [1e7, 6e7, 3.6e8, 2.16e9, 1.296e10, 7.776e10, 1, 9, 121, 2197, 28561, 759375]
    assert entries(record, "kid_bonuses")[:3] == [
        {"kind": "linear", "per": 10.0},
        {"kind": "linear", "per": 2.0},
        {"kind": "curve", "most": 20.0, "half": 25.0},
    ]
    # The upgrades the Menagerie added: linear in a level of their own, and one curve.
    assert len(entries(record, "kid_bonuses")) == 12
    assert entries(record, "kid_bonuses")[6] == {"kind": "linear", "per": 100.0}
    assert entries(record, "kid_bonuses")[9] == {"kind": "curve", "most": 125.0, "half": 100.0}
    assert entries(record, "kid_bonuses")[11] == {"kind": "linear", "per": 1.0}
    assert len(entries(record, "kid_unlock_levels")) == 14
    assert (record["kid_first_cost"], record["kid_first_chance"]) == (2e7, 0.1)
    assert (record["shrine_levels"], record["bonus_from"]) == (100.0, 200.0)
    assert record["dancing_currencies"] == ["Reef_Coral", "Vibrant_Coral"]


def test_a_bonus_of_another_shape_is_refused() -> None:
    source = code(f"Math.sqrt({LV})")
    with pytest.raises(FactNotFound):
        CORAL_RULES.read(parse(source).root_node, source)


def test_the_reef_is_drawn_from_the_game(newest: Callable[[], Version]) -> None:
    version = newest()
    tables = json.loads(CoralReef(Source.for_version(version), version.version).page().text)["_tables"]
    assert tables["fish"]["rows"] and all(one["place"] for one in tables["fish"]["rows"])
    kid = tables["kid"]["rows"]
    assert kid and all(one["cost"] > 0 and one["cost_growth"] >= 1 for one in kid)
    unlocks = [one["unlock_level"] for one in kid if one.get("unlock_level") is not None]
    assert unlocks == sorted(unlocks)
    assert all(one["currency"] for one in tables["dancing"]["rows"])


def test_singularity_mode_is_its_own_table_and_the_transmute_is_the_games_rule(
        newest: Callable[[], Version]) -> None:
    from idleonwikibot.core.wiki.cost_formula import at
    from idleonwikibot.facts.plumbing.rules.game_math import GAME_MATH
    from idleonwikibot.facts.world_7.coral_reef.coral_kid.singularity_rules import (
        SINGULARITY_RULES,
    )
    from idleonwikibot.repos.world_7.coral_reef.coral_kid.coral_kid_upgrade_repo import (
        CoralKidUpgradeRepo,
    )

    version = newest()
    source = Source.for_version(version)
    reef = CoralReef(source, version.version)
    kid, singularity = reef.kid_rows(), reef.singularity_rows()
    assert len(kid) + len(singularity) == len(source.repo(CoralKidUpgradeRepo).as_list)
    assert [one["number"] for one in singularity] == list(range(1, len(singularity) + 1))
    assert all(one["cost_unit"] for one in singularity)
    transmute = reef.transmute_values()["transmute"]
    rules = source.repo(CoralKidUpgradeRepo).rules(SINGULARITY_RULES)
    logs = source.repo(CoralKidUpgradeRepo).rules(GAME_MATH)
    assert rules is not None and logs is not None
    for points, kills, hours, level in ((1e15, 1e8, 200, 0), (1e20, 5e9, 30, 4), (10, 0, 0, 0)):
        read = {"Divinity[24]": points, "OptionsListAccount[623]": kills, "OptionsListAccount[624]": hours,
                'Thingies("CoralKidUpgBonus",7,0)': 10 * level,
                "getLOG(Divinity[24])": logs["getLOG"].run(points),
                "getLOG(OptionsListAccount[623])": logs["getLOG"].run(kills),
                "Log2(OptionsListAccount[623])": logs["Log2"].run(kills)}
        parts = {name: rules[name].run(0, 0, bindings=read) for name in ("CK_BaseValue", "CK_KillMulti", "CK_TimeMulti")}
        game = rules["CK_TotalValue"].run(0, 0, bindings={f'MenagerieStuff("{k}",0,0)': v for k, v in parts.items()})
        page = at(transmute["formula"], 0, {"divinityPts": points, "activeKills": kills, "timeElapsed": hours,
                                            "transmuteLevel": level})
        assert page == math.floor(game)
