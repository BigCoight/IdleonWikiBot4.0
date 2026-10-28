"""The boss rules read from the game's code, and the drops each kill gives.

The readers are checked on snippets written the way the minified bundle writes
them; the repositories on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.enemies.bosses.boss_rules_reader import (
    _emperor_hit,
    _fights,
    _kills,
    _minion_heal,
    _round_ends,
    _spawns,
)
from idleonwikibot.models.enemies.bosses.boss_rules import (
    BossHealth,
    MeritGate,
    WorldBossSpawn,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.bosses.boss_rules_facts import BossRulesFacts
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo

GA = 'a.engine.getGameAttribute'
INFO = f'{GA}("BossInfo")'


def read(reader: Callable[..., Any], code: str, *more: Any) -> Any:
    """``reader`` on ``code``, parsed."""
    source = code.encode()
    return reader(parse(source).root_node, source, *more)


def own(boss: int, place: int, row: int | None = None) -> str:
    """A scene whose health is the row's, with its map and, optionally, the damage row it loads."""
    load = (
        f't={GA}("DNSM"),i={GA}("CustomLists").h.BossDetails[{row}][Math.round(4+c.asNumber({INFO}[{row}][0]))],'
        "t.h.BossDmgValuesZ=i;" if row is not None else ""
    )
    return (f"s{boss}:{{init:function(){{var e=this,t=a.engine,i=c.asNumber({INFO}[{boss}][1]);"
            f"for(t.gameAttributes.h.BossHP=i,t=1;0>t;)t++;a.engine.gameAttributes.h.CurrentMap={place};{load}}}}},")


TIMES = (
    f"s4:{{init:function(){{var e=this;if(0=={INFO}[4][0])var t=a.engine,i=100*c.asNumber({INFO}[4][1]);"
    f"else 1=={INFO}[4][0]?(t=a.engine,i=2500*c.asNumber({INFO}[4][1])):"
    f"(t=a.engine,i=1e6*c.asNumber({INFO}[4][1]));for(t.gameAttributes.h.BossHP=i,t=1;0>t;)t++;"
    "a.engine.gameAttributes.h.CurrentMap=214;}},"
)
FORMULA = (
    's6:{init:function(){var e=this,t=a.engine,i=m._customBlock_Thingies("Boss6HP",0,0);'
    "for(t.gameAttributes.h.BossHP=i,t=1;0>t;)t++;a.engine.gameAttributes.h.CurrentMap=266;}}"
)
THINGIES = (
    'm._customBlock_Thingies=function(e,t,i){if("Boss6HP"==e)return '
    f'135e12*Math.pow(1.52,c.asNumber({GA}("OptionsListAccount")[369]));return 0}};'
)
DOOR = (
    "c.getMouseX()>1&&(0==this._GeneralInfo[4][6]||1==this._GeneralInfo[4][6]||2==this._GeneralInfo[4][6]||"
    "3==this._GeneralInfo[4][6]||4==this._GeneralInfo[4][6])&&2>c.asNumber("
    f"{INFO}[0|c.asNumber(this._GeneralInfo[4][6])][0])&&(x=1);"
)


def fights_text(gap: str = "") -> str:
    scenes = own(0, 29) + gap + own(1, 66, 1) + gap + own(2, 114, 2) + gap + own(3, 165, 2) + TIMES + FORMULA
    return f"z={{{scenes}}};{THINGIES}{DOOR}"


def test_each_fight_s_health_map_damage_row_and_difficulties_are_read() -> None:
    fights = {one["boss"]: one for one in read(_fights, fights_text())["fights"]}
    assert [one["map"] for one in fights.values()] == [29, 66, 114, 165, 214, 266]
    # Amarok loads no list in its scene: the door's, its own. The Troll loads Chizoar's.
    assert [one["damage_row"] for one in fights.values()] == [0, 1, 2, 2, 4, 5]
    assert fights[4]["health"] == {"kind": "row_times", "times": [100.0, 2500.0, 1e6]}
    assert fights[5]["health"] == {"kind": "showdowns", "thingy": "Boss6HP", "base": 135e12,
                                   "ratio": 1.52, "counter": 369}
    assert [one["difficulties"] for one in fights.values()] == [3, 3, 3, 3, 3, 1]


def test_a_fight_missing_its_multiplied_scene_is_refused() -> None:
    with pytest.raises(FactNotFound, match="multiplied"):
        read(_fights, fights_text().replace(TIMES, ""))


def test_the_emperor_s_hit_and_the_mole_s_heal_are_read() -> None:
    hit = (
        "z={_customEvent_Boss_HIT:function(){var t=a.engine,i=x._customBlock_PlayerHPmax()/10;"
        f't.gameAttributes.h.dummyDamageDealt=i,9999999<{GA}("dummyDamageDealt")&&(x=1),'
        f'i=Math.min(m._customBlock_Thingies("Boss6HP",0,0),{GA}("BossHP")+.02*m._customBlock_Thingies("Boss6HP",0,0))}}}};'
    )
    assert read(_emperor_hit, hit, "Boss6HP") == {"max_hp_divisor": 10.0, "cap": 9999999.0, "heal": 0.02}
    heal = (
        f'"w5b6"==this._MonsterType&&214=={GA}("CurrentMap")&&(i=1,'
        f"c.runLater(15e3,(function(t){{if(.5<c.asNumber({GA}(\"MonsterHP\")[0]))"
        f"0=={INFO}[4][0]?(a.engine.gameAttributes.h.DummyNumber=1.5,i=a.engine,s=1):"
        f"1=={INFO}[4][0]?(a.engine.gameAttributes.h.DummyNumber=2,i=a.engine,s=2):"
        "(a.engine.gameAttributes.h.DummyNumber=2,i=a.engine,s=3)}),this.actor));"
    )
    assert read(_minion_heal, heal) == {"monster": "w5b6", "map": 214, "boss": 4, "delay": 15000.0,
                                        "percent": [1.5, 2.0, 2.0]}


def test_the_map_where_a_hit_ends_the_round_is_read() -> None:
    text = (f'165=={GA}("CurrentMap")&&(n.__cast(c.engine.behaviors.getBehavior("SceneEvents_94"),zd)'
            '._STUFF[6]=-1,c.shoutToScene("_customEvent_Minigame_over"));')
    assert read(_round_ends, text) == 165


def kill(keys: list[str], crystal: str, key: str | None) -> str:
    """One kill handler: difficulty chooses the list, three rolls, then the splices."""
    marks = ",".join(f'a.engine.gameAttributes.h.DummyText3="{one}"' for one in keys)
    roll = f'x._customBlock_GenerateMonsterDrops(1,""+{GA}("DummyText3"))'
    tasks = f'c.asNumber({GA}("Tasks")[2][1][4])'
    text = (
        f"{marks},i._DummyList={roll},{roll},{roll};"
        f'i._DummyList3=[],i._DummyList3.push("{crystal}"),i._DummyList3.push(1),s.splice(e,0,i._DummyList3),'
        f'(600>c.asNumber({GA}("OptionsListAccount")[195])&&{tasks}/12>c.randomFloat()&&'
        '(i._DummyList3=[],i._DummyList3.push("PremiumGem"),i._DummyList3.push(1),s.splice(e,0,i._DummyList3)),'
        f"{tasks}/12>c.randomFloat()+.85&&600>c.asNumber({GA}(\"OptionsListAccount\")[195])&&"
        '(i._DummyList3=[],i._DummyList3.push("PremiumGem"),i._DummyList3.push(1),s.splice(e,0,i._DummyList3)))'
    )
    if key:
        text += (f',c.asNumber({GA}("Tasks")[2][0][4])/25>c.randomFloat()&&'
                 f'(i._DummyList3=[],i._DummyList3.push("{key}"),i._DummyList3.push(1),s.splice(e,0,i._DummyList3))')
    return text + ",e=0,t=i._DummyList.length;" + " " * 700


def test_each_kill_s_lists_rolls_and_splices_are_read() -> None:
    kills = read(_kills, kill(["wolfA", "wolfB", "wolfC"], "Crystal1", "Key1") + kill(["Boss6"], "Crystal6", None))
    assert [one["monsters"] for one in kills] == [["wolfA", "wolfB", "wolfC"], ["Boss6"]]
    assert [one["rolls"] for one in kills] == [3, 3]
    amarok = kills[0]["splices"]
    assert [one["item"] for one in amarok] == ["Crystal1", "PremiumGem", "PremiumGem", "Key1"]
    assert "merit" not in amarok[0]
    assert amarok[1]["merit"] == {"world": 1, "index": 4, "per": 12.0, "offset": 0.0}
    assert amarok[1]["below"] == {"counter": 195, "limit": 600.0}
    assert amarok[2]["merit"]["offset"] == 0.85
    # The key's gate is its own, not the gem's before it.
    assert amarok[3]["merit"] == {"world": 0, "index": 4, "per": 25.0, "offset": 0.0}
    assert "below" not in amarok[3]


def test_world_boss_spawns_are_read_once_per_monster() -> None:
    save = f'c.asNumber({GA}("OptionsListAccount")[96])'
    text = (f"for(i=0,_=0|Math.min(10,Math.floor(Math.pow({save}-3,.55)));i<_;)"
            'k._customBlock_CreateMonster("mini3a",1,2);'
            f"this._FadeRockWall2=Math.min(6,Math.max(0,Math.floor(Math.pow(c.asNumber({GA}"
            '("OptionsListAccount")[226])-3,.5)))),k._customBlock_CreateMonster("mini6a",1,2);')
    assert read(_spawns, text) == [
        {"monster": "mini3a", "counter": 96, "offset": 3.0, "power": 0.55, "cap": 10},
        {"monster": "mini6a", "counter": 226, "offset": 3.0, "power": 0.5, "cap": 6},
    ]


def test_a_spawn_schedule_matches_the_wiki_s_typed_days() -> None:
    slush = WorldBossSpawn(monster="mini3a", counter=96, offset=3, power=0.55, cap=10)
    assert [slush.first_day(n) for n in range(1, 11)] == [4, 7, 11, 16, 22, 29, 38, 47, 58, 69]
    mush = WorldBossSpawn(monster="mini4a", counter=98, offset=3, power=0.5, cap=8)
    assert [mush.first_day(n) for n in range(1, 9)] == [4, 7, 12, 19, 28, 39, 52, 67]
    assert slush.spawns(3) == 0
    assert slush.spawns(10_000) == 10


def test_health_is_the_row_times_its_multiplier_or_the_showdown_formula() -> None:
    kattlekruk = BossHealth(kind="row_times", times=[100, 2500, 1e6])
    assert [kattlekruk.at(1e9, d) for d in range(3)] == [1e11, 2.5e12, 1e15]
    emperor = BossHealth(kind="showdowns", thingy="Boss6HP", base=135e12, ratio=1.52, counter=369)
    assert emperor.at(1e9, 0) == 135e12
    assert round(emperor.after(3) / 1e12, 3) == 474.094


def test_a_merit_gate_its_highest_level_cannot_pass_is_unreachable() -> None:
    assert MeritGate(world=1, index=4, per=12).reachable(8)
    assert not MeritGate(world=1, index=4, per=12, offset=0.85).reachable(8)


EMPEROR_RULES = {
    "boss_rules": {
        "fights": [
            {"boss": 5, "map": 266, "damage_row": 2, "difficulties": 1,
             "health": {"kind": "showdowns", "thingy": "Boss6HP", "base": 135e12, "ratio": 1.52, "counter": 369}},
        ],
        "emperor_hit": {"max_hp_divisor": 10, "cap": 9999999, "heal": 0.02},
        "minion_heal": {"monster": "w5b6", "map": 214, "boss": 4, "delay": 15000, "percent": [1.5, 2, 2]},
        "round_ends_on_map": 165,
        "kills": [{"monsters": ["Boss6"], "rolls": 3, "splices": [
            {"item": "Crystal6", "quantity": 1},
            {"item": "PremiumGem", "quantity": 1, "merit": {"world": 1, "index": 4, "per": 12, "offset": 0},
             "below": {"counter": 195, "limit": 600}},
            {"item": "PremiumGem", "quantity": 1, "merit": {"world": 1, "index": 4, "per": 12, "offset": 0.85}},
        ]}],
        "spawns": [],
    }
}
MERITS = [[], [["x"]] * 4 + [["World_bosses_can_now_drop_gems._+7%", "gem_drop_rate_per_purchase!",
                              "0", "0", "0", "8", "1", "bonusGiven", "BonusPerLv", "Blank420q", "TaskSa4", "7"]]]


@pytest.fixture
def emperor(tmp_path: Path) -> Version:
    directory = tmp_path / "1.00"
    directory.mkdir()
    lists = {name: [["COIN", "1", "1000000", "N/A"], ["CardsZ22", str(chance), "1", "N/A"]]
             for name, chance in (("Boss6", 0.0005), ("Boss6A", 0.001), ("Boss6B", 0.001), ("Boss6C", 0.001))}
    for name, payload in (("MonsterDrops", lists), ("_customblocks", EMPEROR_RULES), ("TaskShopDesc", MERITS)):
        (directory / f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")
    return Version("1.00", tmp_path)


def test_the_emperor_holds_the_list_his_kill_rolls(emperor: Version) -> None:
    drops = MonsterDropRepo.load(emperor)
    card = next(one for one in drops.require("Boss6A").drops if one.item == "CardsZ22")
    assert float(card.chance) == 0.0005
    # No fight rolls these three: no monster is given as their source.
    assert [drops.get(name) for name in ("Boss6", "Boss6B", "Boss6C")] == [None, None, None]


def test_a_kill_s_splices_are_its_crystal_first_and_its_reachable_merit_rows_last(emperor: Version) -> None:
    drops = MonsterDropRepo.load(emperor).require("Boss6A").drops
    assert [one.item for one in drops] == ["Crystal6", "COIN", "CardsZ22", "PremiumGem"]
    gem = drops[-1]
    assert float(gem.chance) == pytest.approx(1 / 12)
    assert gem.quest_link == "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"


def test_reads_the_boss_rules(cut: Callable[..., Version]) -> None:
    rules = BossRulesFacts.load(cut()).row()
    assert rules is not None
    assert [one.damage_row for one in rules.fights] == [0, 1, 2, 2, 2, 2]
    assert rules.fight(4) is not None and rules.fight(4).health.times == [100, 2500, 1e6]
    assert [one.monster for one in rules.spawns] == ["mini4a", "mini3a", "mini6a", "mini5a"]
    assert [kill.monsters[0] for kill in rules.kills] == ["wolfA", "Boss2A", "Boss3A", "Boss4A", "Boss5A", "Boss6"]
