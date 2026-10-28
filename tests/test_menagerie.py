"""The Luminous Menagerie: its code facts, repositories and data page.

The cost growth reader is checked on a snippet written the way the minified
bundle writes it; the repositories and the page on build 1.23, against the
game's own screen at rank 12 (``.claude/context/menagerie-1.23.png``).
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, pointed
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.cost_formula import at, total
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.enemies.omega_ball_drop import OMEGA_BALL_DROP
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_cost_growth import (
    MENAGERIE_COST_GROWTH,
)
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_boost_repo import (
    MenagerieBoostRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_mission_repo import (
    MenagerieMissionRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_rank_repo import (
    MenagerieRankRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)
from idleonwikibot.subjects.world_7.luminous_menagerie.menagerie import Menagerie

GROWTH = (
    'if("CostExponent"==e)return D.contains(["8","10","12"],""+i)?35:D.contains(["17","5","2"],""+i)?22.8'
    ':6==i?3.5:D.contains(["0","1","7"],""+i)?{}:1.3;'
)


def block(branch: str) -> bytes:
    return f"q._customBlock_MenagerieStuff=function(e,t,i){{{branch}return 0}};".encode()


def read_growth(code: bytes) -> object:
    """The cost growth fact read from ``code``, pointed at its branch as the facts pass points it."""
    return MENAGERIE_COST_GROWTH.read(pointed(parse(code), code, MENAGERIE_COST_GROWTH.at, None), code)


def test_the_cost_growth_is_read() -> None:
    code = block(GROWTH.format("2.1"))
    record = read_growth(code)
    assert record == {
        "groups": [
            {"boosts": [8, 10, 12], "growth": 35.0}, {"boosts": [17, 5, 2], "growth": 22.8},
            {"boosts": [6], "growth": 3.5}, {"boosts": [0, 1, 7], "growth": 2.1},
        ],
        "otherwise": 1.3,
    }


def test_a_growth_of_another_shape_is_refused() -> None:
    code = block(GROWTH.format("Math.sqrt(i)"))
    with pytest.raises(FactNotFound):
        read_growth(code)


@pytest.fixture(scope="module")
def build(cut: Callable[..., Version]) -> Loader:
    return Loader.for_version(cut())


def test_lists_every_row(build: Loader) -> None:
    assert len(build.get(MenagerieMissionRepo).by_key) == 33
    assert len(build.get(MenagerieUnlockRepo).by_key) == 25
    assert len(build.get(MenagerieBoostRepo).by_key) == 25


def test_missions_rise_a_step_a_claim(build: Loader) -> None:
    first = build.get(MenagerieMissionRepo).by_key["0"]
    # The screen at 8 claims: "Reach a Total Account LV of 20,000".
    assert (first.base, first.step) == (4000, 2000)
    assert first.base + first.step * 8 == 20000


def test_unlocks_cost_as_the_screen_shows(build: Loader) -> None:
    unlocks = build.get(MenagerieUnlockRepo).as_list
    assert [one.cost for one in unlocks[:5]] == [10, 27, 82, 259, 793]
    assert [one.rank for one in unlocks[5:10]] == [6, 7, 9, 11, 13]
    assert str(unlocks[0].text) == "You can now find the Verisimilitude Artifacts"
    assert unlocks[4].hover is None
    # 1 in 5,000 with no Omega Ball owned, before Drop Rarity.
    assert unlocks[6].odds == 5000


def test_boosts_cost_as_the_screen_shows(build: Loader) -> None:
    boosts = build.get(MenagerieBoostRepo).as_list
    # The screen: Lv 2 costs 31, Lv 1 costs 32, then 37, 100 and 253 at Lv 0.
    shown = [(0, 2), (1, 1), (2, 0), (3, 0), (4, 0)]
    assert [round(at(boosts[one].cost_formula, level)) for one, level in shown] == [31, 32, 37, 100, 253]
    assert [one.first_cost for one in boosts[:5]] == [5, 13, 37, 100, 253]
    # Levels 0 and 1 of the first boost, by hand, each rounded as the screen shows it:
    # 5 + round(3 + 1 + 5 × 2.1).
    assert total(boosts[0].cost_formula, 0, 2) == 5 + 15
    assert [one.rank for one in boosts[4:8]] == [5, 6, 8, 10]


def test_ranks_take_the_shells_the_rule_gives(build: Loader) -> None:
    ranks = build.get(MenagerieRankRepo).as_list
    assert [one.shells for one in ranks[:4]] == [1, 2, 2, 3]
    assert (ranks[8].shells, ranks[10].shells, ranks[22].shells, ranks[45].shells) == (4, 5, 8, 14)
    assert ranks[-1].rank == 45
    assert (ranks[-1].unlocks, ranks[-1].boosts) == (25, 25)
    assert ranks[3].total_shells == 1 + 2 + 2


def test_page(cut: Callable[..., Version]) -> None:
    page = json.loads(Menagerie(Source.for_version(build := cut()), build.version).page().text)
    tables = page["_tables"]
    assert {name: len(one["rows"]) for name, one in tables.items()} == {
        "missions": 33, "unlocks": 25, "boosts": 25, "ranks": 46, "jellies": 6, "jelly_panels": 8,
    }
    first = tables["missions"]["rows"][0]
    assert first["requirement"] == {"kind": "add", "per": 2000, "base": 4000, "counter": "claim"}
    assert first["picture_file"] == "Menagerie Mission 1.png"
    rank_one = next(one for one in tables["ranks"]["rows"] if one["rank"] == 1)
    assert rank_one["unlock_text"] == "You can now find the Verisimilitude Artifacts"
    # The rank box's formulas, under the names Module:Menagerie reads them by.
    values = tables["ranks"]["values"]
    assert sorted(values) == [
        "boosts_open", "boosts_open_note", "shells_for_the_next_rank", "shells_for_the_next_rank_note",
        "shells_spent_reaching_it", "shells_spent_reaching_it_note", "unlocks_open", "unlocks_open_note",
    ]
    # Each formula as the box shows it until a rank is typed.
    assert values["unlocks_open_note"] == "min(25, min(7, Rank) + floor(max(0, Rank - 7) / 2))"
    assert values["shells_spent_reaching_it_note"] == "the Shells for the next rank, summed over Ranks 0 to Rank - 1"


def test_rank_box_agrees_with_every_rank(build: Loader) -> None:
    repo = build.get(MenagerieRankRepo)
    outputs = dict(repo.calculator())
    shells, unlocks, boosts = outputs["Shells for the next rank"], outputs["Unlocks open"], outputs["Boosts open"]
    for one in repo.as_list:
        assert at(shells, one.rank) == one.shells
        assert total(shells, 0, one.rank) == one.total_shells
        assert (at(unlocks, one.rank), at(boosts, one.rank)) == (one.unlocks, one.boosts)
    assert outputs["Shells spent reaching it"] == f"sumlevels(0, L, {shells})"


def test_jellies_open_with_their_unlocks(build: Loader) -> None:
    from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_jelly_repo import (
        MenagerieJellyRepo,
    )

    jellies = build.get(MenagerieJellyRepo).as_list
    assert [one.colour for one in jellies] == ["Pink", "Blue", "Red", "Silver", "Yellow", "Green"]
    # Unlocks 4, 6, 8, 11, 13 and 24 ("Unlock the ... Jellyfish within the Menagerie").
    assert [one.unlock for one in jellies] == [4, 6, 8, 11, 13, 24]
    assert [one.rank for one in jellies] == [4, 6, 9, 15, 19, 41]


def test_jelly_calculators_are_the_games(build: Loader) -> None:
    from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_jelly_repo import (
        MenagerieJellyPanelRepo,
        MenagerieJellyRepo,
    )

    boxes = {one.colour: dict(one.box_outputs or []) for one in build.get(MenagerieJellyRepo).as_list}
    # Each Ladle the Blue Jellyfish holds is an hour of Cooking a day (3,600 seconds).
    assert at(boxes["Blue"]["Hours of Cooking a day"], 5) == 5
    # Red: floor(days ^ 0.74), at least 1.
    assert [at(boxes["Red"]["Re-reading multiplier"], days) for days in (1, 10, 100)] == [1, 5, 30]
    # Yellow: 1e5 * max(3.2, 8 - 0.15 T) ^ T by the four builds' levels added up.
    assert [round(at(boxes["Yellow"]["Next build costs"], levels)) for levels in (0, 1)] == [100000, 785000]
    panels = build.get(MenagerieJellyPanelRepo).by_key
    assert at(panels["Pink: Shell"].cost_formula or "", 1) == 5e37
    assert at(panels["Pink: Lumi"].cost_formula or "", 2) == pytest.approx(3.6e31)
    assert [panels[f"Silver: {name}"].first_cost for name in ("Obol MISC", "Fragments")] == [200, 25]
    assert (panels["Silver: Obol MISC"].per_level, panels["Silver: Fragments"].base) == (1, 0.1)
    assert [panels[f"Yellow: Build {n}"].per_level for n in (1, 2, 3, 4)] == [25, 15, 10, 3]


CHAPTERS = 'a.engine.getGameAttribute("CustomLists").h.SpelunkChapters'
DAYS = 'a.engine.getGameAttribute("Menagerie")'
SPELUNK = 'a.engine.getGameAttribute("Spelunk")'
#: The button, the daily tick, the page read and the multiplier's rule, as the game writes them.
REREAD = (
    "q._customBlock_Spot=function(){"
    f"if(3==this._PersonalNUM&&1==q._customBlock_IsXYmouseWithinBounds(this._DN3+254,this._DN3+347,this._DN4+145,this._DN4+191)&&0<{DAYS}[0][6]){{"
    f"for(r=0;14>r;){{o=r++;if(0<{DAYS}[4][o]){{"
    'for(DummyNumber=o,DummyNumber3=1,_=0,o=0|Math.min(Math.ceil(q._customBlock_MenagerieStuff("RedJellyReadingMulti",0,0)/3'
    "+c.randomFloatBetween(0,3)),7);o>_;){_++;"
    f"for(u=0,g={CHAPTERS}[DummyNumber].length;g>u;){{l=u++;"
    f"if(c.randomFloat()<Math.min(.5,(l+.5)/4)&&DummyNumber3>={CHAPTERS}[DummyNumber][Math.round({CHAPTERS}[DummyNumber].length-(l+1))][5]"
    f"||0==Math.round({CHAPTERS}[DummyNumber].length-(l+1))){{"
    f"{SPELUNK}[8][Math.round(4*DummyNumber+Math.round({CHAPTERS}[DummyNumber].length-(l+1)))]"
    '=q._customBlock_MenagerieStuff("RedJellyReadingMulti",0,0)*m._customBlock_Spelunk("PageReadingLVgains",DummyNumber3,0)'
    f"+{SPELUNK}[8][Math.round(4*DummyNumber+Math.round({CHAPTERS}[DummyNumber].length-(l+1)))],"
    'PopupType=DummyNumber,DummyText2="SpelunkRead",'
    'DummyNumber2=q._customBlock_MenagerieStuff("RedJellyReadingMulti",0,0)*m._customBlock_Spelunk("PageReadingLVgains",DummyNumber3,0),'
    "DummyNumber3=l,c.createRecycledActor(c.getActorType(262),Math.min(865,c.randomInt(100,500)),c.randomInt(40,450),0);break}}}}}}}}"
    f"{DAYS}[0][6]=0}}}};"
    'q._customBlock_Day=function(){q._customBlock_JellyOperation("BloodcellDaily",0,0);'
    f'1==q._customBlock_MenagerieStuff("SideJellyUnlocked",2,0)&&({DAYS}[0][6]=Math.round({DAYS}[0][6]+1))}};'
    "q._customBlock_Read=function(){PageReadingLVgains;"
    f'1==q._customBlock_MenagerieStuff("SideJellyUnlocked",2,0)&&({DAYS}[4][0|DummyNumber]={DAYS}[4][0|DummyNumber]'
    '+a.engine.getGameAttribute("ItemQuantity")[0|this._ItemDragID])};'
    f'if("RedJellyReadingMulti"==e)return Math.floor(Math.max(1,Math.pow({DAYS}[0][6],.74)));'
).encode()


def _reread(code: bytes) -> dict[str, Json]:
    from idleonwikibot.facts.world_7.jelly_operation.red_jelly_reread import (
        RED_JELLY_REREAD,
    )

    return table(RED_JELLY_REREAD.read(parse(code).root_node, code))


def test_the_red_jelly_reread_is_read() -> None:
    assert _reread(REREAD) == {
        "divisor": 3.0, "spread": 3.0, "most": 7, "cap": 0.5, "offset": 0.5, "over": 4.0,
        "column": 5, "power": 0.74, "jelly": 2, "days": 6,
    }


@pytest.mark.parametrize(("old", "new"), [
    (b"/3+", b"/3*"),
    (b"[0][6]=0}", b"[0][7]=0}"),
    (b";break}", b"}"),
    (b'"SideJellyUnlocked",2,0)&&(a.engine.getGameAttribute("Menagerie")[0][6]', b'"SideJellyUnlocked",2,0)&&(a.engine.getGameAttribute("Menagerie")[0][7]'),
    (b'"SideJellyUnlocked",2,0)&&(a.engine.getGameAttribute("Menagerie")[4]', b'"SideJellyUnlocked",3,0)&&(a.engine.getGameAttribute("Menagerie")[4]'),
], ids=["count", "reset slot", "first raise ends", "tick slot", "totals of another jelly"])
def test_a_changed_reread_refuses_the_fact(old: bytes, new: bytes) -> None:
    assert old in REREAD
    with pytest.raises(FactNotFound):
        _reread(REREAD.replace(old, new, 1))


def test_red_jelly_rereads_and_omega_chance(cut: Callable[..., Version]) -> None:
    page = json.loads(Menagerie(Source.for_version(build := cut()), build.version).page().text)
    red = next(one for one in page["_tables"]["jellies"]["rows"] if one["colour"] == "Red")
    # 100 days kept: multiplier 30, so 10 re-reads of a chapter, and at most 7 are allowed;
    # 1 day: multiplier 1, so 1 re-read, up to 4 with the random 0 to 3 added.
    outputs = dict(red["box_outputs"])
    assert [at(outputs[name], 100) for name in outputs] == [30, 7, 7]
    assert [at(outputs[name], 1) for name in outputs] == [1, 1, 4]
    # Each try's chance, as many tries as the longest chapter has bonuses.
    assert red["reread_tries"] == [0.125, 0.375, 0.5, 0.5]
    # The Omega Arcade Ball chance: 1 in 5,000 at none found, 1 in 122,500 at one (before Drop Rarity).
    unlocks = Source.for_version(cut()).repo(MenagerieUnlockRepo)
    drop = unlocks.fact(OMEGA_BALL_DROP)
    assert drop is not None and [one.position for one in unlocks.as_list if one.odds is not None] == [drop.unlock]
    chance = page["_tables"]["unlocks"]["values"]["omega_chance"]
    assert [round(1 / at(chance, balls)) for balls in (0, 1, 2)] == [5000, 122500, 796250]


OMEGA_DROP = (
    b'q._customBlock_Kill=function(){-1==u.getCurrentSceneName().indexOf("Tutorial")&&216!=CurrentMap'
    b'&&-1==u.getCurrentSceneName().indexOf("wLavaAhole")&&1==q._customBlock_MenagerieStuff("UnlockOwned",6,0)'
    b'&&q._customBlock_MenagerieStuff("OmegaArcBallChance",0,0)*h._customBlock_TotalStats("Drop_Rarity")>c.randomFloat()'
    b'&&(a.engine.getGameAttribute("OptionsListAccount")[625]=Math.round(a.engine.getGameAttribute("OptionsListAccount")[625]+1),'
    b'a.engine.getGameAttribute("OptionsListAccount")[626]=Math.round(a.engine.getGameAttribute("OptionsListAccount")[626]+1),'
    b'DropSomething("ArcBallOmega",1,0,0,0,node,0,x,y))};'
)


def test_the_omega_ball_drop_is_read() -> None:
    from idleonwikibot.facts.enemies.omega_ball_drop import OMEGA_BALL_DROP as FACT

    assert table(FACT.read(parse(OMEGA_DROP).root_node, OMEGA_DROP)) == {"map": 216, "unlock": 6, "found": 626}
    changed = OMEGA_DROP.replace(b'"Drop_Rarity")>', b'"Drop_Rarity")<')
    with pytest.raises(FactNotFound):
        FACT.read(parse(changed).root_node, changed)
