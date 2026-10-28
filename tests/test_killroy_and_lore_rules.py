"""Killroy's Skull Shop and room upgrades, and the Lore Journal's reads, from the game's code.

The readers are checked on snippets written the way the minified bundle writes
them; the repositories on build 1.22 against values traced by hand in
``.claude/context/state/killroy.md``.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.facts.world_2.killroy.killroy_room_rules import KILLROY_ROOM
from idleonwikibot.facts.world_2.killroy.skull_shop.killroy_shop_rules import KILLROY_SHOP
from idleonwikibot.facts.world_7.spelunking.spelunking_lore.lore_page_read import (
    LORE_PAGE_READ,
)
from idleonwikibot.models.world_2.killroy.skull_shop.bonus_reading import BonusReading
from idleonwikibot.repos._core.rule_text import readable
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_2.killroy.killroy_room_upgrade_facts import (
    KillroyRoomUpgradeFacts,
)
from idleonwikibot.repos.world_2.killroy.skull_shop.killroy_skull_shop_repo import (
    KillroySkullShopRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_lore.spelunking_chapter_repo import (
    SpelunkingChapterRepo,
)
from idleonwikibot.subjects.world_2.killroy import killroy
from idleonwikibot.subjects.world_7.spelunking.tables import spelunking_chapter_rows

GA = "a.engine.getGameAttribute"
OLA = f'{GA}("OptionsListAccount")'


def behaviour(name: str, methods: str) -> str:
    return (
        f'z["scripts.{name}"]=C,C.__name__="scripts.{name}",'
        f"C.prototype=E(ta.prototype,{{{methods}}});"
    )


def read(reader: Callable[[Any, bytes], Any], code: str) -> dict[str, Any]:
    source = code.encode()
    return dict(reader(parse(source).root_node, source))


BONUSES = (
    "m._customBlock_RandomEvent=function(e,t,i){"
    f'if("KillroyBonuses"==e)return 0==t?1+c.asNumber({OLA}[228])/(300+c.asNumber({OLA}[228])):'
    f"1==t?c.asNumber({OLA}[467])/(200+c.asNumber({OLA}[467]))*10:1;return 0}};"
)
RIFT = (
    "m._customBlock_RiftStuff=function(e,t){"
    f'if("KillroyXtra"==e)return 50>c.asNumber({GA}("Rift")[0])?0:1;'
    'if("KillroyXtra2"==e)return 1==m._customBlock_RiftStuff("KillroyXtra",0)'
    f"&&3<=c.asNumber({OLA}[466])?1:0;return 0}};"
)
CLICKS = (
    'click:function(){if(1==m._customBlock_RiftStuff("KillroyXtra",0)&&f())'
    "this._DummyRepeatIndex=Math.round(Math.floor((c.getMouseX()-94)/66)+10);"
    'else if(1==m._customBlock_RiftStuff("KillroyXtra2",0)&&f())'
    "this._DummyRepeatIndex=Math.round(Math.floor((c.getMouseX()-94)/66)+15)},"
)
PURCHASES = (
    'buy:function(){if(g())if(h(),"0"!=x)'
    '(.1>c.randomFloat()?q._customBlock_DropSomething(y.replace(""+w,"#",""+c.randomInt(2,3)),1,c.randomInt(3,8))'
    ':q._customBlock_DropSomething(y.replace(""+w,"#",""+c.randomInt(1,2)),1,c.randomInt(3,8)));'
    f"else 11==this._Qinfo[7]?{OLA}[228]=c.asNumber({OLA}[228])+1:"
    f"15==this._Qinfo[7]&&(2>c.asNumber({OLA}[467])?6>c.randomInt(1,100)?"
    f"({OLA}[467]=Math.round(c.asNumber({OLA}[467])+1),p()):p():"
    f"{OLA}[467]=Math.round(c.asNumber({OLA}[467])+1))}},"
)
DISPLAY = (
    "draw:function(){11==this._Qinfo[7]?this._DummyText2=y.replace(this._DummyText2,\"{\","
    '""+Math.floor(100*m._customBlock_RandomEvent("KillroyBonuses",0,0))/100):'
    f"15==this._Qinfo[7]&&2<=c.asNumber({OLA}[467])?"
    '(this._DummyText="Permanently_boosts_your_Gallery",this._DummyText2="Multiplier_by_+}x",'
    'this._DummyText2=y.replace(this._DummyText2,"}",""+Math.floor(m._customBlock_RandomEvent("KillroyBonuses",1,0))/100)):0}'
)
READERS = (
    'm._customBlock_Sailing=function(e){if("BoatArtiMulti"==e)return 2*Math.max(1,m._customBlock_RandomEvent("KillroyBonuses",0,0));return 0};'
    'm._customBlock_Summoning=function(e){if("AllMasterclassDropz"==e)return(1+m._customBlock_RandomEvent("KillroyBonuses",0,0)/100)*2;return 0};'
    'm._customBlock_Gallery=function(e){if("GalleryBonusMulti"==e)return 1+(3*u+(m._customBlock_RandomEvent("KillroyBonuses",1,0)+v))/100;'
    'if("PodiumsOwned_Lv2"==e)return Math.round(2*u+(Math.min(2,m._customBlock_RandomEvent("KillroyBonuses",1,0))+v));return 0};'
)
SHOP = BONUSES + RIFT + behaviour("ActorEvents_122", CLICKS + PURCHASES + DISPLAY) + READERS


def test_the_shop_is_read() -> None:
    record = read(KILLROY_SHOP.read, SHOP)
    assert record["tier_first_offers"] == {"KillroyXtra": 10, "KillroyXtra2": 15}
    assert record["purchases"] == [
        {"offer": 11, "slot": 228, "chance": 1.0, "while_below": None},
        {"offer": 15, "slot": 467, "chance": 0.05, "while_below": 2},
        {"offer": 15, "slot": 467, "chance": 1.0, "while_below": None},
    ]
    assert [(one["offer"], one["bonus"], one["mark"], one["text"], one["from_count"]) for one in record["shown"]] == [
        (11, 0, "{", None, None),
        (15, 1, "}", "Multiplier_by_+}x", 2),
    ]
    assert record["candy"] == {"chance": 0.1, "then": [2, 3], "otherwise": [1, 2]}


def test_each_reader_keeps_the_term_around_the_call() -> None:
    # The term is what decides agreement: `max(1, v)` applies the shop's
    # multiplier, `1 + v / 100` applies a hundredth of it.
    readers = {(one["place"], one["term"], one["sum"]) for one in read(KILLROY_SHOP.read, SHOP)["readers"]}
    call = 'm._customBlock_RandomEvent("KillroyBonuses",{},0)'
    assert readers == {
        ("Sailing.BoatArtiMulti", f"Math.max(1,{call.format(0)})", "none"),
        ("Summoning.AllMasterclassDropz", f"(1+{call.format(0)}/100)", "none"),
        ("Gallery.GalleryBonusMulti", call.format(1), "percent"),
        ("Gallery.PodiumsOwned_Lv2", f"Math.min(2,{call.format(1)})", "plain"),
    }


def test_a_shop_with_no_tier_click_is_refused() -> None:
    # Without it the second and third rows would be published as open from the start.
    with pytest.raises(FactNotFound, match="KillroyXtra"):
        third_row = (
            'else if(1==m._customBlock_RiftStuff("KillroyXtra2",0)&&f())'
            "this._DummyRepeatIndex=Math.round(Math.floor((c.getMouseX()-94)/66)+15)"
        )
        read(KILLROY_SHOP.read, SHOP.replace(third_row, ""))


ROOM_CHOICE = (
    "_event_killroy:function(){if(f()&&(this._dummynumber=Math.round(c.getMouseX()/112),"
    f"1==this._GenINFO[68]&&(c.asNumber({OLA}[108])>=Math.pow(2*this._dummynumber,"
    "Math.min(this._dummynumber,2))||0==this._dummynumber)"
    f'&&this._dummynumber<Math.round(3+c.asNumber({GA}("Dream")[4]))&&0<=this._dummynumber))'
    f"{{{OLA}[Math.round(this._dummynumber+106)]=c.asNumber({OLA}[Math.round(this._dummynumber+106)])+1,"
    f"{OLA}[108]=c.asNumber({OLA}[108])+1}}}},"
    f"start:function(){{this._GenINFO.push(100+c.asNumber({OLA}[106]))}}"
)
ROOM_KILL = (
    f"kill:function(){{.5<c.asNumber({OLA}[107])&&c.randomFloat()<.01*(1+c.asNumber({OLA}[107])/100)"
    '&&(.5>c.randomFloat()?q._customBlock_DropSomething("Pearl4",1):'
    'q._customBlock_DropSomething("DungCredits"+c.randomInt(1,2),1))}'
)
ROOM = behaviour("ActorEvents_481", ROOM_CHOICE) + behaviour("ActorEvents_1", ROOM_KILL)


def test_the_room_choice_and_each_slot_s_effect_are_read() -> None:
    record = read(KILLROY_ROOM.read, ROOM)
    assert record["first_slot"] == 106
    assert record["runs_slot"] == 108
    assert record["unlock"] == {
        "input": "this._dummynumber",
        "expression": "Math.pow(2*this._dummynumber,Math.min(this._dummynumber,2))",
        "always": 0,
    }
    timer, drops = record["upgrades"]
    assert timer["reads"] == [
        {"kind": "value", "expression": f"100+c.asNumber({OLA}[106])", "needs_level": False, "drops": []}
    ]
    (chance,) = drops["reads"]
    assert chance["kind"] == "chance"
    assert chance["needs_level"] is True
    assert [(one["item"], one["share"]) for one in chance["drops"]] == [
        ("Pearl4", 0.5),
        ("DungCredits1", 0.25),
        ("DungCredits2", 0.25),
    ]


def test_a_slot_read_in_no_known_shape_is_refused() -> None:
    # A row with no effect would be published as an upgrade that does nothing.
    with pytest.raises(FactNotFound, match="slot 106"):
        read(KILLROY_ROOM.read, ROOM.replace("this._GenINFO.push(", "g("))


LORE = behaviour(
    "ActorEvents_38",
    f'read:function(){{if(99.9>c.asNumber({GA}("ItemQuantity")[0|this._ItemDragID]))g();'
    f'else for(e=0,t={GA}("CustomLists").h.SpelunkChapters[0|D].length;e<t;)'
    "if(i=e++,c.randomFloat()<Math.min(.5,(i+.5)/4)"
    f'&&c.asNumber({GA}("ItemQuantity")[0|this._ItemDragID])>=c.asNumber({GA}("CustomLists").h.SpelunkChapters[0|D]'
    f'[Math.round({GA}("CustomLists").h.SpelunkChapters[0|D].length-(i+1))][5])'
    f'||0==Math.round({GA}("CustomLists").h.SpelunkChapters[0|D].length-(i+1))){{h();break}}}}',
) + (
    'm._customBlock_Spelunk=function(e,t,i){if("MaxDailyPageReads"==e)return 5;'
    'if("PageReadingLVgains"==e)return Math.floor(t/100);return 0};'
)


def test_the_page_read_is_read() -> None:
    record = read(LORE_PAGE_READ.read, LORE)
    assert {key: record[key] for key in ("try_chance", "pages_column", "tried_from_end", "fallback_bonus", "refused_below")} == {
        "try_chance": {"input": "i", "expression": "Math.min(.5,(i+.5)/4)"},
        "pages_column": 5,
        "tried_from_end": 1,
        "fallback_bonus": 0,
        "refused_below": 99.9,
    }
    assert record["daily_reads"]["expression"] == "5"


def test_a_read_with_no_fallback_is_refused() -> None:
    # Without the fallback a read could raise nothing, and the chances would
    # not add up to one.
    with pytest.raises(FactNotFound):
        read(LORE_PAGE_READ.read, LORE.replace("||0==Math.round", "&&0==Math.round"))


def test_a_rule_is_printed_with_its_terms_as_symbols() -> None:
    expression = f"(1+.05*c.asNumber({OLA}[107]))/Math.max(10,Math.pow(c.asNumber({OLA}[114]),2))"
    symbols = {"OptionsListAccount[107]": "L", "OptionsListAccount[114]": "T"}
    assert readable(expression, symbols) == "(1 + 0.05 · L) / max(10, T^2)"
    assert readable("Math.pow(2*this._n,Math.min(this._n,2))", {"this._n": "n"}) == "(2 · n)^min(n, 2)"


def test_a_term_nobody_named_is_refused() -> None:
    # Printed as it is, the engine's text would read as part of the formula.
    with pytest.raises(RuleRefused):
        readable(f"1+c.asNumber({OLA}[107])", {})


def test_skull_shop_rows_16_and_17_apply_a_hundredth(cut: Callable[..., Version]) -> None:
    repo = KillroySkullShopRepo.load(cut())
    masterclass = repo.require("16").bonus
    assert masterclass is not None
    assert (masterclass.base, masterclass.gain, masterclass.half) == (1, 1.3, 200)
    # Shown ceil(100 · 1.4333) / 100; applied 1 + 1.4333 / 100.
    assert masterclass.example_shown == 1.44
    assert [(one.place, one.term, one.reading) for one in masterclass.readers] == [
        ("Summoning.AllMasterclassDropz", "1 + v / 100", BonusReading.Disagrees)
    ]
    assert masterclass.readers[0].example_applied == pytest.approx(1.0143333)
    # The shop's 2.30x cap is x1.023 applied.
    assert masterclass.readers[0].cap_applied == pytest.approx(1.023)
    exp = repo.require("17").bonus
    assert exp is not None and exp.disagrees
    assert {one.place for one in exp.readers} == {"ResearchStuff.ResearchEXPmulti", "Spelunk.SpelunkingExpMulti"}


def test_skull_shop_tiers_and_rewards(cut: Callable[..., Version]) -> None:
    repo = KillroySkullShopRepo.load(cut())
    assert [(one.offer, one.tier, one.unlocked_by, one.unlocked_at) for one in repo.as_list if one.offer in (9, 10, 15)] == [
        (9, 1, None, None),
        (10, 2, "KillroyXtra", 50),
        (15, 3, "KillroyXtra2", 3),
    ]
    candy = repo.require("0")
    assert [(one.item, one.share) for one in candy.rewards] == [
        ("Timecandy1", 0.45),
        ("Timecandy2", 0.5),
        ("Timecandy3", 0.05),
    ]
    # The filler `Timecandy1` of an offer that drops nothing is not a reward.
    assert repo.require("11").reward_id is None
    artifacts = repo.require("11").bonus
    assert artifacts is not None and not artifacts.disagrees
    assert [one.price for one in repo.as_list] == [5, 9, 10, 3, 6, 4, 8, 1, 8, 5, 4, 9, 5, 6, 7, 15, 7, 6, 10, 12]


def test_room_upgrades(cut: Callable[..., Version]) -> None:
    rows = KillroyRoomUpgradeFacts.load(cut()).as_list
    assert [(one.slot, one.runs_to_unlock, one.kind) for one in rows] == [
        (106, 0, "value"),
        (107, 2, "chance"),
        (108, 16, "chance"),
        (109, 36, "count"),
        (110, 64, "chance"),
        (111, 100, "chance"),
    ]
    skulls = rows[2]
    # 0.25 · (1 + L / 100) · 0.1 reaches the 0.25 cap at level 900.
    assert skulls.cap_level == 900
    assert rows[0].formula == "100 + L" and rows[0].per_level == 1
    assert [(one.item, one.share) for one in rows[5].drops] == [("Pearl4", 0.5), ("Pearl5", 0.45), ("Pearl6", 0.05)]
    talents = rows[1].item_cycle
    assert len(talents) == 36 and talents[:8] == [f"TalentPoint{n}" for n in (1, 2, 3, 4, 1, 2, 3, 6)]


def test_lore_chances(cut: Callable[..., Version]) -> None:
    chapters = SpelunkingChapterRepo.load(cut()).as_list
    no_escape = chapters[3]
    assert no_escape.thresholds == [100, 4000, 100000, 2500000]
    # The request's own example: the fourth bonus of Chapter 4 at 12.5%.
    assert no_escape.bonuses[3].read_chances == [0, 0, 0, 0.125]
    assert no_escape.bonuses[0].read_chances == [1, 0.5, 0.3125, 0.2734375]
    # Chapter 6's first bonus lists 5,000 pages; the game never checks it.
    kelp = chapters[5]
    assert (kelp.bonuses[0].required_pages, kelp.bonuses[0].least_pages) == (5000, 100)
    for chapter in chapters:
        for stack in range(len(chapter.thresholds)):
            assert sum(one.read_chances[stack] for one in chapter.bonuses) == pytest.approx(1)


def test_killroy_page_states_both_figures(cut: Callable[..., Version]) -> None:
    published = json.loads(killroy.Killroy(Source.for_version(build := cut()), build.version).page().text)
    page = {name: expanded(published["_tables"][name]) for name in ("shop", "rooms", "prime")}
    masterclass = page["shop"][16]["bonus"]
    assert masterclass["curve"] == "1 + 1.3 · L / (200 + L)"
    assert (masterclass["from"], masterclass["to"], masterclass["exampleShown"]) == (1, 2.3, 1.44)
    assert [(one["reading"], round(one["applied"], 4)) for one in masterclass["readers"]] == [("Disagrees", 1.0143)]
    assert [one["item"] for one in page["shop"][0]["rewards"]] == ["1 HR Time Candy", "2 HR Time Candy", "4 HR Time Candy"]
    assert [one["runs"] for one in page["rooms"]] == [0, 2, 16, 36, 64, 100]
    # Past 200 % the Rift's figure and damage part: 201 % shows 3.01x, damage takes 3.00x.
    assert page["prime"][201] == {"percent": 201, "kills": 572784, "damage": 200}
    assert page["prime"][29]["damage"] == 29
    # A game function's name keeps its underscores: the notes name it so.
    assert "Gallery.PodiumsOwned_Lv2" in json.dumps(page["shop"])
    assert published["_tables"]["prime"]["values"] == {"percent": killroy.PRIME_FORMULA,
                                                      "damage": killroy.PRIME_DAMAGE_FORMULA}


def test_chapter_rows_carry_their_read_chances(cut: Callable[..., Version]) -> None:
    rows = spelunking_chapter_rows(Source.for_version(cut()))
    fourth = next(one for one in rows if one["chapter"] == 4 and one["order"] == 4)
    assert fourth["thresholds"] == [100, 4000, 100000, 2500000]
    assert fourth["readChances"] == [0, 0, 0, 0.125]
    assert (fourth["leastPages"], fourth["tryChance"]) == (2500000, 0.125)


def test_the_ball_offer_is_limited_to_fifty_a_week(cut: Callable[..., Version]) -> None:
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.world_2.killroy.killroy import shop

    rows = {row["offer"]: row for row in shop(Source.for_version(cut()))}
    assert rows[5]["weeklyLimit"] == 50
    assert rows[4]["weeklyLimit"] is None
