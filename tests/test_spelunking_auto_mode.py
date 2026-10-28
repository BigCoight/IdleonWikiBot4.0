"""How Spelunking's Auto button plays a delve, read from the game's code.

The reader is checked on a snippet written the way the minified bundle writes
it; the timings against values worked by hand; the repository on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_7.spelunking.spelunking_auto_mode import (
    SPELUNKING_AUTO_MODE,
)
from idleonwikibot.models.world_7.spelunking.auto_mode import (
    AutoElixirWhen,
    AutoFlagSource,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.spelunking.spelunking_auto_mode_repo import (
    SpelunkingAutoModeRepo,
)
from idleonwikibot.subjects.world_7.spelunking import page as spelunking_page

GA = "a.engine.getGameAttribute"
G = "this._GenINFO"
EQ = f'{GA}("Spelunk")[7][s]'

SPELUNK = (
    'm._customBlock_Spelunk=function(e,t,i){if("Other"==e)return 0;'
    f'if("CanWeUseAUTO"==e)return(1==m._customBlock_Spelunk("ShopUpgBonus",12,0)||1<=c.asNumber({GA}("GemItemsPurchased")[43]))'
    f'&&15<=c.asNumber({GA}("OptionsListAccount")[478])?1:0;'
    f'if("AutoFullClearNECESSARY"==e)return 1=={GA}("OptionsListAccount")[538]?1:0;return 0}};'
    "a.STEP_SIZE=10;"
)

ELIXIRS = (
    f"0=={EQ}&&0=={G}[107][0]&&(this._DN1=1),"
    f"1=={EQ}&&1=={G}[110][1]&&({G}[110][1]=0,this._DN1=1),"
    f"2=={EQ}&&0=={G}[107][2]&&(this._DN1=1),"
    f"3=={EQ}){{for(n=this._DN2=0,r={G}[52].length;n<r;)_=n++,this._DN2+=m._customBlock_Spelunk(\"StaminaMax\",_,0);"
    f"c.asNumber({G}[108])>.6*this._DN2&&(this._DN1=1)}}"
    f"if(4=={EQ}&&1=={G}[110][4]&&(1>5/Math.pow(1+m._customBlock_Spelunk(\"ElixirEffectQTY\",4,0)/100,"
    f"c.asNumber({G}[107][4])-1)||0=={G}[107][4])&&(this._DN1=1),"
    f"5=={EQ}&&1=={G}[110][5]&&({G}[110][5]=0,this._DN1=1),"
    f"6!={EQ}&&7!={EQ}||(this._DN1=1),"
    f"8=={EQ}&&1=={G}[110][8]&&0=={G}[107][5]&&({G}[110][8]=0,this._DN1=1),1==this._DN1)"
)

ACTION = (
    f"if(1=={G}[96]&&0=={G}[75]&&({G}[100]=Math.round(c.asNumber({G}[100])-(1+(c.asNumber({G}[143])"
    f"+Math.floor(c.asNumber({G}[143])/4)))),-35>c.asNumber({G}[100]))){{"
    f"for(e=this._DN1={G}[100]=0;5>e;)if(s=e++,-1!={EQ}){{if({ELIXIRS}"
    f'{{this._TRIGGEREDtext="b"+s,this._customEvent_InsideCavernStuff(),{G}[100]=-15;break}}}}'
    f"if(0==this._DN1){{for(e=0;25>e;){{for(s=e++,this._DL1[0]=c.randomInt(0,143),n=0;n<r;)"
    f'k._customBlock_DistanceEqn(1,2,3,4)<=c.asNumber({GA}("CustomLists").h.Spelunky[10][0|{G}[92]])&&f()}}'
    f'c.asNumber(this._DL1[4])<c.asNumber({GA}("CustomLists").h.Spelunky[12][0|{G}[92]])&&g()}}}}'
)

CAVE = (
    'z["scripts.ActorEvents_713"]=ob,ob.__name__="scripts.ActorEvents_713",ob.prototype=E(ta.prototype,{'
    f"_event_4:function(){{{ACTION}}},"
    f'_event_2:function(){{if(1==q)if(0=={G}[96])f();else if(c.asNumber({G}[143])<c.asNumber({GA}("GemItemsPurchased")[43]))g()}},'
    f'rock:function(){{{G}[47][0][1]=k._customBlock_addImgInst("CaveRockExit"+h.string({G}[50])+".png"),{G}[73]=1,1=={G}[96]&&({G}[100]=130)}},'
    f'swing:function(){{c.randomFloat()>Math.pow(m._customBlock_Spelunk("POW",0,0)/2,.6)?({G}[110][4]=1,f()):g()}},'
    f'_customEvent_InsideCavernStuff:function(){{if(-1!=this._TRIGGEREDtext.indexOf("q")){{{G}[110][1]=1,{G}[110][8]=1;'
    f"for(var i=0;144>i;){{var n=i++;1=={G}[46][n]&&.007>c.randomFloat()&&({G}[110][5]=1)}}}}}}}});"
)


def read(code: str) -> dict[str, Json]:
    source = code.encode()
    return table(SPELUNKING_AUTO_MODE.read(parse(source).root_node, source))


def test_the_rule_is_read() -> None:
    record = read(SPELUNK + CAVE)
    assert {name: value for name, value in record.items() if name != "elixirs"} == {
        "shop_upgrade": 12,
        "gem_item": 43,
        "tutorial_option": 478,
        "tutorial_steps": 15,
        "full_clear_option": 538,
        "update_ms": 10,
        "step_base": 1,
        "extra_step_every": 4,
        "acts_below": -35,
        "after_elixir": -15,
        "after_hole": 130,
        "spot_tries": 25,
        "grid_cells": 144,
        "reach_list": 10,
        "cost_list": 12,
    }


def test_each_elixir_rule_is_read_by_its_shape() -> None:
    assert read(SPELUNK + CAVE)["elixirs"] == [
        {"elixir": 0, "when": "inactive", "effect": 0},
        {"elixir": 1, "when": "flag", "source": "new_depth"},
        {"elixir": 2, "when": "inactive", "effect": 2},
        {"elixir": 3, "when": "stamina", "fraction": 0.6},
        {"elixir": 4, "when": "decayed", "decay_base": 5, "decay_quantity": 4, "effect": 4, "source": "failed_pow"},
        {"elixir": 5, "when": "flag", "source": "new_depth_chance", "chance": 0.007, "cells": 144},
        {"elixir": 6, "when": "always"},
        {"elixir": 7, "when": "always"},
        {"elixir": 8, "not_while_effect": 5, "when": "flag", "source": "new_depth"},
    ]


def test_an_elixir_rule_of_a_new_shape_is_refused() -> None:
    # Read as one of the known rules, a changed condition would be published
    # under the old explanation.
    changed = CAVE.replace(f"2=={EQ}&&0=={G}[107][2]", f"2=={EQ}&&9=={G}[99]")
    with pytest.raises(FactNotFound, match="elixir rule"):
        read(SPELUNK + changed)


def test_tiers_capped_by_another_purchase_are_refused() -> None:
    changed = CAVE.replace('GemItemsPurchased")[43]))g()', 'GemItemsPurchased")[44]))g()')
    with pytest.raises(FactNotFound, match="capped"):
        read(SPELUNK + changed)


def test_tiers_and_pauses(cut: Callable[..., Version]) -> None:
    rule = SpelunkingAutoModeRepo.load(cut()).require("auto")
    # 35 // step + 1 updates of 10 ms: steps 1, 2, 3, 4 and 6.
    assert [rule.updates(tier) for tier in range(rule.max_tier + 1)] == [36, 18, 12, 9, 6]
    assert [rule.seconds(tier) for tier in (0, 4)] == [0.36, 0.06]
    assert rule.updates(0, rule.after_elixir) == 21
    assert rule.updates(0, rule.after_hole) == 166
    assert rule.shop_upgrade == "Auto Button"
    by_elixir = {one.elixir: one for one in rule.elixirs}
    assert sorted(by_elixir) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert by_elixir[5].when is AutoElixirWhen.DECAYED and by_elixir[5].decay_percent == 20
    assert by_elixir[9].source is AutoFlagSource.NEW_DEPTH and by_elixir[9].not_while == 6


def test_page_lists_every_elixir(cut: Callable[..., Version]) -> None:
    page = spelunking_page._payload(Source.for_version(build := cut()), build.version)
    auto = page["auto"]
    assert [one["seconds"] for one in auto["tiers"]] == [0.36, 0.18, 0.12, 0.09, 0.06]
    # Elixirs 10 to 12 are tested by no Auto rule: the game never uses them on Auto.
    assert [one["position"] for one in auto["elixirs"] if one["when"] == "never"] == [10, 11, 12]
    assert next(one for one in auto["elixirs"] if one["position"] == 5)["decayDepths"] == 9
