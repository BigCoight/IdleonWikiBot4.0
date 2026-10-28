"""Orion's and Poppy's bonus sizes and final-reset rewards, read from the game's code.

The readers are checked on snippets written the way the minified bundle writes
them; the repositories on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_1.orion.mega_rewards import MEGA_REWARDS
from idleonwikibot.facts.world_1.orion.orion_bonuses import ORION_BONUSES
from idleonwikibot.facts.world_2.poppy.poppy_bonuses import POPPY_BONUSES
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_1.orion.mega_reward_facts import MegaRewardFacts
from idleonwikibot.repos.world_1.orion.orion_bonus_repo import OrionBonusRepo

ACCOUNT = 'a.engine.getGameAttribute("OptionsListAccount")'
MULTIPLIERS = '(1+m._customBlock_Thingies("LegendPTS_bonus",26,0)/100)'


def bonus(name: str, at: int, base: str, slot: int, cycle: int) -> str:
    level = f"c.asNumber({ACCOUNT}[{slot}])" + (f"-{at}" if at else "")
    return f'a.engine.getGameAttribute("DNSM").h.{name}[{at}]={base}{MULTIPLIERS}*Math.max(0,Math.ceil(({level})/{cycle}))'


def bonuses(owl: list[str], roo: list[str]) -> bytes:
    lines = [bonus("OwlBonus", at, base, 255, 6) for at, base in enumerate(owl)]
    lines += [bonus("RooBonus", at, base, 271, 7) for at, base in enumerate(roo)]
    return ("function f(e){" + ",".join(lines) + "}").encode()


def test_each_bonus_is_its_leading_literal_or_one() -> None:
    source = bonuses(["5*", "10*", ""], [".5*"])
    tree = parse(source).root_node
    assert ORION_BONUSES.read(tree, source) == {"slot": 255, "cycle": 6.0, "bases": [5.0, 10.0, 1.0]}
    assert POPPY_BONUSES.read(tree, source) == {"slot": 271, "cycle": 7.0, "bases": [0.5]}


def test_a_bonus_missing_from_the_list_is_refused() -> None:
    # Bonuses 0 and 2 are assigned; 1 is not.
    lines = [bonus("OwlBonus", 0, "5*", 255, 6), bonus("OwlBonus", 2, "10*", 255, 6)]
    source = ("function f(e){" + ",".join(lines) + "}").encode()
    with pytest.raises(FactNotFound):
        ORION_BONUSES.read(parse(source).root_node, source)


def screen(fill: str) -> bytes:
    """One behaviour pushing both screens' lists and drawing them, as the bundle does."""
    pushes = [
        "-1", '"Maple,Amethyst"', '"Makes_10x.|Now_{x_higher."', "-1", '"Squid,Eel"', '"Unlocks.|Now_{x."'
    ]
    init = ",".join(f"this._GenINFO.push({one})" for one in pushes)
    draw = (
        # Each screen is drawn in a branch of its own; each name in the last arm
        # of the test for a repeated reward.
        "if(0==this._DN2){"
        'this._DN1>9?this._DT1="":this._DT1=(""+h.string(this._GenINFO[1])).split(",")[0]+"_Megafeather",'
        'this._DT1=""+(""+h.string(this._GenINFO[2])).split("|")[0],'
        f'this._DT1=y.replace(this._DT1,"{{",""+Math.round(10*(6+.5*(c.asNumber({ACCOUNT}[262])-10)))/10)}}else{{'
        'this._DN1>9?this._DT1="":this._DT1=(""+h.string(this._GenINFO[4])).split(",")[0]+"_Megafish",'
        'this._DT1=""+(""+h.string(this._GenINFO[5])).split("|")[0],'
        f"this._DT1=y.replace(this._DT1,\"{{\",{fill})}}"
    )
    return (
        'z["scripts.ActorEvents_1"]=ma,ma.__name__="scripts.ActorEvents_1",'
        f"ma.prototype=E(ta.prototype,{{init:function(){{{init}}},draw:function(){{{draw}}}}});"
    ).encode()


def test_each_screens_rewards_and_the_last_ones_repeat_are_read() -> None:
    source = screen(f'""+Math.round(10*(3.5+.25*(c.asNumber({ACCOUNT}[279])-12)))/10')
    record = table(MEGA_REWARDS.read(parse(source).root_node, source))
    assert record["orion"] == {
        "kind": "Megafeather",
        "names": ["Maple", "Amethyst"],
        "descriptions": ["Makes_10x.", "Now_{x_higher."],
        "repeat": {"first": 6.0, "step": 0.5, "from": 10, "slot": 262},
    }
    assert table(record, "poppy")["names"] == ["Squid", "Eel"]
    assert table(record, "poppy")["repeat"] == {"first": 3.5, "step": 0.25, "from": 12, "slot": 279}


def test_a_last_reward_filled_another_way_is_refused() -> None:
    source = screen('""+this._DN1')
    with pytest.raises(FactNotFound):
        MEGA_REWARDS.read(parse(source).root_node, source)


def test_has_the_live_tables_figures(cut: Callable[..., Version]) -> None:
    version = cut()
    assert [one.amount for one in OrionBonusRepo.load(version).as_list] == [5, 10, 2, 4, 1, 2]
    rewards = MegaRewardFacts.load(version)
    assert str(rewards.require("orion:0").name) == "Maple Megafeather"
    assert str(rewards.require("poppy:11").name) == "Eclectic Megafish"
