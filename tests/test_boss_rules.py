"""The boss rules read from the game's code, and the drops each kill gives.

The parts are checked on snippets written the way the minified bundle writes
them; the repositories on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest
from bundle_snippets import behaviour

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.enemies.bosses.boss_rules import (
    PARTS,
    emperor_hit,
    fights,
    kills,
    spawns,
)
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.values import rows, table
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
#: A scene's health set, then the loop that sets its parts' defence.
SETS = "for(t.gameAttributes.h.BossHP=i,i=0;100>i;)i++;"


def parts(code: str, *names: str) -> dict[str, Json]:
    """The fact's parts ``names`` read on ``code``, parsed."""
    source = code.encode()
    return table(Join({name: PARTS[name] for name in names})(parse(source).root_node, source))


def scene(number: int, init: str, *more: str) -> str:
    """A boss scene: its ``init``, and any other methods."""
    return behaviour(f"SceneEvents_{number}", "ma", ",".join((f"init:function(){{var e=this;{init}}}", *more)))


def own(boss: int, place: int, row: int | None = None) -> str:
    """A scene whose health is the row's, with its map and, optionally, the damage row it loads."""
    load = (
        f't={GA}("DNSM"),i={GA}("CustomLists").h.BossDetails[{row}][Math.round(4+c.asNumber({INFO}[{row}][0]))],'
        "t.h.BossDmgValuesZ=i;" if row is not None else ""
    )
    return scene(10 + boss, f"var t=a.engine,i=c.asNumber({INFO}[{boss}][1]);{SETS}"
                            f"a.engine.gameAttributes.h.CurrentMap={place};{load}")


TIMES = scene(
    14, f"if(0=={INFO}[4][0])var t=a.engine,i=100*c.asNumber({INFO}[4][1]);"
    f"else 1=={INFO}[4][0]?(t=a.engine,i=2500*c.asNumber({INFO}[4][1])):"
    f"(t=a.engine,i=1e6*c.asNumber({INFO}[4][1]));{SETS}a.engine.gameAttributes.h.CurrentMap=214;",
)
FORMULA_INIT = f'var t=a.engine,i=m._customBlock_Thingies("Boss6HP",0,0);{SETS}a.engine.gameAttributes.h.CurrentMap=266;'
THINGIES = (
    'm._customBlock_Thingies=function(e,t,i){if("Boss6HP"==e)return '
    f'135e12*Math.pow(1.52,c.asNumber({GA}("OptionsListAccount")[369]));return 0}};'
)
DOOR = behaviour("ActorEvents_167", "mb", "_event_BossDoor2:function(){"
                 "c.getMouseX()>1&&(0==this._GeneralInfo[4][6]||1==this._GeneralInfo[4][6]||2==this._GeneralInfo[4][6]||"
                 "3==this._GeneralInfo[4][6]||4==this._GeneralInfo[4][6])&&2>c.asNumber("
                 f"{INFO}[0|c.asNumber(this._GeneralInfo[4][6])][0])&&(x=1)}}")
FIGHT_PARTS = ("row", "row_times", "showdowns", "maps", "loads", "formulas", "raise")


def fights_text() -> str:
    scenes = own(0, 29) + own(1, 66, 1) + own(2, 114, 2) + own(3, 165, 2) + TIMES + scene(16, FORMULA_INIT)
    return f"{scenes}{THINGIES}{DOOR}"


def test_each_fight_s_health_map_damage_row_and_difficulties_are_read() -> None:
    read = {table(one)["boss"]: table(one) for one in fights(parts(fights_text(), *FIGHT_PARTS))}
    assert [one["map"] for one in read.values()] == [29, 66, 114, 165, 214, 266]
    # Amarok loads no list in its scene: the door's, its own. The Troll loads Chizoar's.
    assert [one["damage_row"] for one in read.values()] == [0, 1, 2, 2, 4, 5]
    assert read[4]["health"] == {"kind": "row_times", "times": [100.0, 2500.0, 1e6]}
    assert read[5]["health"] == {"kind": "showdowns", "thingy": "Boss6HP", "base": 135e12,
                                 "ratio": 1.52, "counter": 369}
    assert [one["difficulties"] for one in read.values()] == [3, 3, 3, 3, 3, 1]


def test_a_fight_missing_its_multiplied_scene_is_refused() -> None:
    with pytest.raises(FactNotFound, match="row_times"):
        fights(parts(fights_text().replace(TIMES, ""), *FIGHT_PARTS))


def test_the_emperor_s_hit_and_the_mole_s_heal_are_read() -> None:
    hit = (
        "_customEvent_Boss_HIT:function(){var t=a.engine,i=x._customBlock_PlayerHPmax()/10;"
        f't.gameAttributes.h.dummyDamageDealt=i,9999999<{GA}("dummyDamageDealt")&&'
        "(a.engine.gameAttributes.h.dummyDamageDealt=9999999),"
        f'i=Math.min(m._customBlock_Thingies("Boss6HP",0,0),{GA}("BossHP")+.02*m._customBlock_Thingies("Boss6HP",0,0)),'
        "t.gameAttributes.h.BossHP=i}"
    )
    read = parts(scene(16, FORMULA_INIT, hit), "showdowns", "share", "cap", "heal")
    assert emperor_hit(read) == {"max_hp_divisor": 10.0, "cap": 9999999.0, "heal": 0.02}
    heal = (
        f'"w5b6"==this._MonsterType&&214=={GA}("CurrentMap")&&(i=1,'
        f'c.runLater(15e3,(function(t){{if(.5<c.asNumber({GA}("MonsterHP")[0])&&1<{GA}("BossHP")){{'
        f"0=={INFO}[4][0]?(a.engine.gameAttributes.h.DummyNumber=1.5,i=a.engine,s=1):"
        f"1=={INFO}[4][0]?(a.engine.gameAttributes.h.DummyNumber=2,i=a.engine,s=2):"
        "(a.engine.gameAttributes.h.DummyNumber=2,i=a.engine,s=3)}}),this.actor));"
    )
    minion = table(parts(heal, "minion"), "minion")
    assert (minion["monster"], minion["map"], table(minion, "heal")["delay"]) == ("w5b6", 214, 15000.0)
    assert table(minion, "heal", "shares") == {"boss": 4, "first": 1.5, "second": 2.0, "third": 2.0}


def test_the_map_where_a_hit_ends_the_round_is_read() -> None:
    text = (f'165=={GA}("CurrentMap")&&(n.__cast(c.engine.behaviors.getBehavior("SceneEvents_94"),zd)'
            '._STUFF[6]=-1,c.shoutToScene("_customEvent_Minigame_over"));')
    assert parts(text, "round") == {"round": {"map": 165}}


def kill(method: str, keys: list[str], crystal: str, key: str | None) -> str:
    """One kill handler: difficulty chooses the list, three rolls, then the splices."""
    marks = "".join(f'{n}=={INFO}[0][0]?a.engine.gameAttributes.h.DummyText3="{one}":' for n, one in enumerate(keys[:-1]))
    roll = f'x._customBlock_GenerateMonsterDrops(1,""+{GA}("DummyText3"))'
    tasks = f'c.asNumber({GA}("Tasks")[2][1][4])'
    below = f'600>c.asNumber({GA}("OptionsListAccount")[195])'
    text = (
        f'{marks}a.engine.gameAttributes.h.DummyText3="{keys[-1]}";i._DummyList={roll};s.push({roll}),s.push({roll});'
        f'i._DummyList3=[],i._DummyList3.push("{crystal}"),i._DummyList3.push(1),s.splice(e,0,i._DummyList3),'
        f"({below}&&{tasks}/12>c.randomFloat()&&"
        '(i._DummyList3=[],i._DummyList3.push("PremiumGem"),i._DummyList3.push(1),s.splice(e,0,i._DummyList3)),'
        f"{tasks}/12>c.randomFloat()+.85&&{below}&&"
        '(i._DummyList3=[],i._DummyList3.push("PremiumGem"),i._DummyList3.push(1),s.splice(e,0,i._DummyList3)))'
    )
    if key:
        text += (f',c.asNumber({GA}("Tasks")[2][0][4])/25>c.randomFloat()&&'
                 f'(i._DummyList3=[],i._DummyList3.push("{key}"),i._DummyList3.push(1),s.splice(e,0,i._DummyList3))')
    return f"{method}:function(){{{text}}}"


def test_each_kill_s_lists_rolls_and_splices_are_read() -> None:
    handlers = behaviour("ActorEvents_167", "mb", kill("_event_Boss0Death", ["wolfA", "wolfB", "wolfC"], "Crystal1", "Key1")
                         + "," + kill("_customEvent_EmperorDed", ["Boss6"], "Crystal6", None))
    read = [table(one) for one in kills(parts(handlers, "keys", "rolls", "splices"))]
    assert [one["monsters"] for one in read] == [["wolfA", "wolfB", "wolfC"], ["Boss6"]]
    assert [one["rolls"] for one in read] == [3, 3]
    amarok = rows(read[0], "splices")
    assert [one["item"] for one in amarok] == ["Crystal1", "PremiumGem", "PremiumGem", "Key1"]
    assert "merit" not in amarok[0]
    assert amarok[1]["merit"] == {"world": 1, "index": 4, "per": 12.0, "offset": 0.0}
    assert amarok[1]["below"] == {"counter": 195, "limit": 600.0}
    assert table(amarok[2], "merit")["offset"] == 0.85
    # The key's gate is its own, not the gem's before it.
    assert amarok[3]["merit"] == {"world": 0, "index": 4, "per": 25.0, "offset": 0.0}
    assert "below" not in amarok[3]


def test_world_boss_spawns_are_read_once_per_monster() -> None:
    save = f'c.asNumber({GA}("OptionsListAccount")[96])'
    text = (f"for(i=0,_=0|Math.min(10,Math.floor(Math.pow({save}-3,.55)));i<_;)"
            'k._customBlock_CreateMonster("mini3a",1,2);'
            f"this._FadeRockWall2=Math.min(6,Math.max(0,Math.floor(Math.pow(c.asNumber({GA}"
            '("OptionsListAccount")[226])-3,.5)))),k._customBlock_CreateMonster("mini6a",1,2);')
    assert spawns(parts(text, "spawns")) == [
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
