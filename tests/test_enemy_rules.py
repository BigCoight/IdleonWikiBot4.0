"""The monster rules read from the game's code, and the hats they splice.

The readers are checked on snippets written the way the minified bundle writes
them; the repositories on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.enemy.class_drops import CLASS_DROPS
from idleonwikibot.facts.enemy.enemy_rules import (
    ENEMY_RULES,
    _code_drops,
    _crystal,
    _damage,
    _ninja_hats,
    _player_scaled,
)
from idleonwikibot.models.enemy.enemy_rules import DamageRule
from idleonwikibot.repos.enemy.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.published import published
from idleonwikibot.repos.version import Version

SPAWNER = 'n.__cast(e.behaviors.getBehavior("ActorEvents_1"),B)._MonsterType'
DEFS = 'a.engine.getGameAttribute("MonsterDefinitionsGET")'
CRYSTAL = (
    's=a.engine,r="Crystal"+Math.floor(a.engine.getGameAttribute("CurrentMap")/50),'
    "s.gameAttributes.h.DummyText=r;"
    'var _=a.engine.getGameAttribute("CustomMaps").h.MonsterDrops,o=a.engine.getGameAttribute("DummyText");'
    f"t=_.h[o][0],_=a.engine.getGameAttribute(\"CustomMaps\").h.MonsterDrops,o={SPAWNER},"
    "t[2]=100*c.asNumber(_.h[o][0][2]),"
    f"_={DEFS},o=a.engine.getGameAttribute(\"DummyText\"),i=_.h[o],_={DEFS},o={SPAWNER},"
    "r=15*c.asNumber(_.h[o].h.MonsterHPTotal),i.h.MonsterHPTotal=r,"
    f"_={DEFS},o=a.engine.getGameAttribute(\"DummyText\"),i=_.h[o],"
    'r=30*x._customBlock_ArbitraryCode("CrystalEmbiggener"),'
    f"_={DEFS},o={SPAWNER},t=r*c.asNumber(_.h[o].h.ExpGiven),i.h.ExpGiven=t,"
    f"_={DEFS},o=a.engine.getGameAttribute(\"DummyText\"),i=_.h[o],_={DEFS},o={SPAWNER},"
    "r=2.5*c.asNumber(_.h[o].h.Defence),i.h.Defence=r,"
    f"_={DEFS},o=a.engine.getGameAttribute(\"DummyText\"),t=_.h[o].h.Damages,_={DEFS},o={SPAWNER},"
    "t[0]=2.5*c.asNumber(_.h[o].h.Damages[0]),"
)
LEVEL = 'c.asNumber(a.engine.getGameAttribute("Lv0")[0])'


def scaled(choice: str) -> str:
    """One item trigger spawning a player-scaled monster."""
    return (
        f"{choice},s={DEFS},r=a.engine.getGameAttribute(\"DummyText\"),"
        f"e=s.h[r],t=Math.floor(Math.pow({LEVEL},2.4)),e.h.MonsterHPTotal=t,"
        f"s={DEFS},r=a.engine.getGameAttribute(\"DummyText\"),"
        f"e=s.h[r],t=Math.floor(3.5*Math.pow({LEVEL},1.15)),e.h.ExpGiven=t,"
    )


PUSH = 'a.engine.getGameAttribute("DNSM").h.AddLewtzL.push('
HATS = (
    'if(1==m._customBlock_Ninja("EmporiumBonus",4,0))for(g=0;15>g;)e=g++,'
    'D.contains(a.engine.getGameAttribute("Ninja")[106],"NjItem"+e)&&(_=[],'
    '(t=a.engine.getGameAttribute("DNSM")).h.AddLewtzL=_,'
    f'{PUSH}"EquipmentHats"+Math.round(90+e)),14==e?{PUSH}4e-7):{PUSH}5e-7*Math.pow(.68,e)),'
    f'{PUSH}1),{PUSH}"N/A"),r=a.engine.getGameAttribute("CustomMaps").h.MonsterDrops,'
    'i=""+h.string(a.engine.getGameAttribute("CustomLists").h.RANDOlist[98][e]),r=r.h[i])'
)
HELD = (
    '"babaMummy"==this._MonsterType&&(D.contains(a.engine.getGameAttribute("InventoryOrder"),"Quest56")'
    '||q._customBlock_DropSomething("Quest56",1,0,0,0,this._MonsterNODE,0,0,0))'
)
MEETING = (
    'if(0==a.engine.getGameAttribute("NPCdialogue").h.Bandit_Bob){c.getActor(4).setCurrentFrame(7),'
    'e=a.engine.getGameAttribute("OtherPlayers");var t=""+h.string(a.engine.getGameAttribute("UserInfo")[0]);'
    '0==n.__cast(e.h[t].behaviors.getBehavior("ActorEvents_20"),A)._PlayerNode?c.runLater(200,(function(e){'
    'a.engine.getGameAttribute("NPCdialogue").h.Bandit_Bob=2,'
    'q._customBlock_DropSomething("CardsB14",10,0,0,0,1,0,204,1)}),null):0}'
)


def read(reader: Callable[..., Any], snippet: str) -> Any:
    """``reader`` on ``snippet``, written inside a function as the bundle writes it."""
    source = f"function f(){{{snippet.rstrip(',')}}}".encode()
    return reader(parse(source).root_node, source)


REDUX = 'c.asNumber(a.engine.getGameAttribute("DNSM").h.MonsterDmgRedux'
DAMAGE = (
    'q._customBlock_MonsterDamage=function(e){var t=a.engine.getGameAttribute("DNSM"),'
    'i=x._customBlock_TotalStats("Defence");t.h.MonsterDmgRedux2=i,t=a.engine.getGameAttribute("DNSM"),'
    f"i=e-2.5*Math.pow({REDUX}2),.8);var n=Math.pow({REDUX}2),1.5)/100,s={REDUX}2);"
    "return t.h.MonsterDmgRedux=i/Math.max(1+s/Math.max(e,1)*n,1),"
    f'.5>{REDUX})&&(a.engine.getGameAttribute("DNSM").h.MonsterDmgRedux=0),0}}'
)


def test_the_damage_rule_is_read_and_solves_for_no_damage() -> None:
    record = read(_damage, DAMAGE)
    assert record == {"defence_times": 2.5, "defence_power": 0.8, "scale_power": 1.5, "scale_divide": 100.0,
                      "zero_below": 0.5}
    rule = DamageRule(**record)
    # Baby Troll: 80,000 attack. A monster that does not attack needs no defence.
    assert (rule.defence_for_no_damage(80000), rule.defence_for_no_damage(0)) == (63171.25, 0.0)
    assert rule.damage(80000, 63171.25) < 0.5 <= rule.damage(80000, 63171.24)


def test_the_crystal_copies_its_spawner_at_the_game_s_multipliers() -> None:
    assert read(_crystal, CRYSTAL) == {
        "prefix": "Crystal", "maps_per_world": 50, "coins": 100.0, "hp": 15.0, "exp": 30.0,
        "exp_bonus": "CrystalEmbiggener", "defence": 2.5, "damage": 2.5,
    }


def test_a_crystal_rule_missing_a_multiplier_is_refused() -> None:
    with pytest.raises(FactNotFound, match="defence"):
        read(_crystal, CRYSTAL.replace("r=2.5*c.asNumber(_.h[o].h.Defence)", "r=c.asNumber(_.h[o].h.Defence)"))


def test_every_player_scaled_monster_is_collected_under_one_formula() -> None:
    text = (
        scaled('a.engine.gameAttributes.h.DummyText="slimeR"')
        + scaled('38>c.randomInt(1,100)?a.engine.gameAttributes.h.DummyText="sheepB"'
                 ':a.engine.gameAttributes.h.DummyText="snakeY"')
    )
    assert read(_player_scaled, text) == {
        "monsters": ["slimeR", "sheepB", "snakeY"], "hp_power": 2.4, "exp_times": 3.5, "exp_power": 1.15,
    }


def test_two_player_scaled_formulas_are_refused() -> None:
    text = scaled('a.engine.gameAttributes.h.DummyText="slimeR"') + scaled(
        'a.engine.gameAttributes.h.DummyText="sheepB"').replace("2.4", "2.5")
    with pytest.raises(FactNotFound, match="2 formulas"):
        read(_player_scaled, text)


def test_the_hat_rule_is_read_with_its_list_and_override() -> None:
    assert read(_ninja_hats, HATS) == {
        "emporium_bonus": 4, "count": 15, "owned_slot": 106, "owned_prefix": "NjItem",
        "item_prefix": "EquipmentHats", "first": 90, "base": 5e-07, "ratio": 0.68,
        "overrides": [{"index": 14, "chance": 4e-07}], "quantity": 1.0, "monster_list": 98,
    }


def test_both_kinds_of_code_drop_are_read() -> None:
    assert read(_code_drops, HELD + ";" + MEETING) == [
        {"monster": "babaMummy", "item": "Quest56", "quantity": 1.0, "chance": 1.0, "condition": "none_held"},
        {"monster": "Bandit_Bob", "item": "CardsB14", "quantity": 10.0, "chance": 1.0,
         "condition": "first_meeting", "node": 0},
    ]


def test_build_122_reads_the_enemy_rules(extracted: Callable[[str], Version]) -> None:
    rules = published(ENEMY_RULES).load(extracted("1.22")).row()
    assert rules is not None
    assert rules.player_scaled.monsters == ["slimeR", "crabcakeB", "shovelY", "sheepB", "snakeY"]
    assert [rules.ninja_hats.chance(index) for index in (0, 14)] == [5e-07, 4e-07]


def test_build_122_splices_each_hat_onto_its_world_6_monster(extracted: Callable[[str], Version]) -> None:
    drops = MonsterDropRepo.load(extracted("1.22"))
    troll = drops.get("w6a4")
    assert troll is not None
    hats = [one for one in troll.drops if str(one.item).startswith("EquipmentHats")]
    assert [str(one.item) for one in hats] == ["EquipmentHats93", "EquipmentHats94"]
    assert hats[1].quest_link == "(Mob Cosplay Craze, and the Shogun Helmet found in the Ninja Castle)"
    # Second from the end: the shared table the monster rolls stays last.
    assert str(troll.drops[-1].item) == "DropTable29"
    spliced = [one for _, table in drops.items() for one in table.drops
               if str(one.item).startswith("EquipmentHats") and one.quest_link]
    assert len(spliced) == 15


def test_build_122_reads_the_class_drop_rules(extracted: Callable[[str], Version]) -> None:
    classes = published(CLASS_DROPS).load(extracted("1.22")).row()
    assert classes is not None
    assert (classes.bones.chance, classes.bones.most, classes.bones.excluded) == (0.25, 2, ["Crystal", "Chest"])
    assert (classes.dust.excluded, classes.dust.excluded_map) == (["mini", "baba", "Crystal", "Chest"], 216)
    # Frog's 35 coins: the first bone and the first tachyon, (35) ** 0.9 and (35 / 2) ** 0.9 of them.
    assert (classes.bones.item(35), round(classes.bones.quantity(35) or 0, 2)) == ("Bone0", 24.53)
    assert (classes.tachyons.item(35), round(classes.tachyons.quantity(35) or 0, 2)) == ("Tach0", 13.14)
    # A coin amount the game lists outright: 1,850 coins is the fourth tachyon, forty of it.
    assert (classes.tachyons.item(1850), classes.tachyons.quantity(1850)) == ("Tach3", 40.0)
    assert (classes.medallion_list, classes.medallion_item, classes.novadust_item) == (112, "WWcoin", "Dust4")
