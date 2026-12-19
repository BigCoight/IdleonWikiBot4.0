"""The readers of the event's smaller sites: the monster box drop, items used in
place, the Crossover rewards, the Daily Dig, and the 1.04 ribbon shelf.

Each is checked on a snippet written the way the minified bundle writes it,
then the repositories on 1.22 and on the archived builds that ran an edition.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.events.crossover_rewards import CROSSOVER_REWARDS
from idleonwikibot.facts.events.daily_dig import DAILY_DIG
from idleonwikibot.facts.events.event_box_drop import EVENT_BOX_DROP
from idleonwikibot.facts.events.event_minigames import EVENT_SCREEN
from idleonwikibot.facts.items.item_uses import ITEM_USES
from idleonwikibot.facts.shapes.values import dug, number, rows, table
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.events.crossover_reward_facts import CrossoverRewardFacts
from idleonwikibot.repos.events.daily_dig_facts import DailyDigFacts
from idleonwikibot.repos.events.event_box_drop_repo import EventBoxDropRepo
from idleonwikibot.repos.events.event_minigame_prize_facts import EventMinigamePrizeFacts
from idleonwikibot.repos.items.item_use_outcome_repo import ItemUseOutcomeRepo

SLOT = 'a.engine.getGameAttribute("OptionsListAccount")[{n}]'


def raised(slot: int, by: int) -> str:
    """An account slot raised the way a prize arm raises it."""
    return f"{SLOT.format(n=slot)}={SLOT.format(n=slot)}+{by}"


def screen(pushed: dict[int, str], methods: str) -> bytes:
    """ActorEvents_670 with ``init`` pushing 243 entries, ``pushed`` overriding some."""
    values = [pushed.get(index, "0") for index in range(243)]
    init = "this._GenINFO=[];" + "".join(f"this._GenINFO.push({one});" for one in values)
    return (
        'z["scripts.ActorEvents_670"]=ma,ma.__name__="scripts.ActorEvents_670",'
        f"ma.prototype=E(ta.prototype,{{init:function(){{{init}}},{methods}}});"
    ).encode()


LIVE = {38: '"10 7".split(" ")', 213: "1", 242: '"60%,40%"'}
#: Where the screen reads its entries: the purchase spending the lineup's price from
#: the Event Points, the minigame it may be left from, the loop showing the odds.
READS = (
    '_event_:function(){a.engine.getGameAttribute("OptionsListAccount")[310]=Math.round(c.asNumber('
    'a.engine.getGameAttribute("OptionsListAccount")[310])-c.asNumber(a.engine.getGameAttribute("CustomLists")'
    '.h.NinjaInfo[39][Math.round(2*c.asNumber(this._GenINFO[38][this._GenINFO[39]])+1)]))},'
    '_event_OwlEvent:function(){1==m._customBlock_Thingies("CanExitEventMinigame",this._GenINFO[213],0)&&(x=1)},'
    '_event_5:function(){for(this._DT1=""+this._GenINFO[242],i=0;6>i;)i++}'
)
LEVEL = 'c.asNumber(a.engine.getGameAttribute("Lv0")[0])'
HELD = 'D.contains(a.engine.getGameAttribute("InventoryOrder"),"{item}")'


def drop(item: str, quantity: str = "1") -> str:
    return f"q._customBlock_DropSomething({item},{quantity},0,0,0,this._MonsterNODE)"


KILL = (
    'z["scripts.ActorEvents_1"]=ma,ma.__name__="scripts.ActorEvents_1",'
    "ma.prototype=E(ta.prototype,{_event_KILL:function(){"
    'if(x(),"On"==""+p._customBlock_eventStatus()'
    f"&&12<{LEVEL}"
    f"&&50>c.asNumber({SLOT.format(n=29)})"
    f"&&(1==c.randomInt(1,0|Math.max(3,3+Math.round(2*Math.floor({LEVEL}/25)+20*Math.floor({LEVEL}/300))))"
    f'&&({drop(chr(34) + "Quest109" + chr(34))},{raised(29, 1)},'
    f"50=={SLOT.format(n=29)}&&({raised(325, 1)})),"
    f'{HELD.format(item="Quest111")}||{drop(chr(34) + "Quest111" + chr(34))},'
    f'{HELD.format(item="Quest119")}&&0!={SLOT.format(n=615)}||'
    f'({drop(chr(34) + "Quest119" + chr(34))},{SLOT.format(n=615)}=1)))y()}}}});'
)


def test_the_box_drop_is_its_gates_roll_and_cap() -> None:
    source = KILL.encode()
    record = table(EVENT_BOX_DROP.read(parse(source).root_node, source))
    assert (record["place"], record["item"], record["level_above"]) == (
        "ActorEvents_1._event_KILL",
        "Quest109",
        12,
    )
    assert record["one_in_terms"] == {
        "at_least": 3,
        "base": 3,
        "steps": [{"times": 2, "per_levels": 25}, {"times": 20, "per_levels": 300}],
    }
    assert record["caps"] == [{"slot": 29, "below": 50}]
    assert record["on_drop"] == {"29": 1.0}
    assert record["at_cap"] == {"slot": 29, "at": 50, "raises": {"325": 1.0}}


def test_a_level_held_under_a_cap_is_kept_as_the_rolls_level_cap() -> None:
    capped = f"Math.min(1e4,{LEVEL})"
    source = KILL.replace(f"Math.floor({LEVEL}/", f"Math.floor({capped}/").encode()
    record = table(EVENT_BOX_DROP.read(parse(source).root_node, source))
    assert table(record, "one_in_terms")["level_cap"] == 10000
    assert [one["per_levels"] for one in rows(table(record, "one_in_terms"), "steps")] == [25, 300]


def test_a_roll_of_another_shape_keeps_its_text_without_terms() -> None:
    source = KILL.replace("Math.max(3,3+", "Math.max(4,3+").encode()
    record = table(EVENT_BOX_DROP.read(parse(source).root_node, source))
    assert record["one_in_terms"] is None
    assert dug(record, str, "one_in").startswith("Math.max(4,")

def test_a_token_beside_the_roll_is_withheld_by_its_own_test() -> None:
    source = KILL.encode()
    tokens = rows(EVENT_BOX_DROP.read(parse(source).root_node, source), "tokens")
    assert [(one["item"], one["sets"]) for one in tokens] == [("Quest111", {}), ("Quest119", {"615": 1})]
    assert dug(tokens[1], str, "unless").endswith(f"0!={SLOT.format(n=615)}")


def inventory(uses: str) -> bytes:
    """The inventory's handler with ``uses`` as its ``if`` chain."""
    return (
        'z["scripts.ActorEvents_38"]=ma,ma.__name__="scripts.ActorEvents_38",'
        f"ma.prototype=E(ta.prototype,{{_event_Use:function(){{{uses}}}}});"
    ).encode()


def used(item: str) -> str:
    return f'"{item}"==""+h.string(a.engine.getGameAttribute("InventoryOrder")[0|this._ItemDragID])'


def test_an_item_used_in_place_hands_out_its_rolled_slots() -> None:
    source = inventory(
        f"if({used('Quest120')}).22>c.randomFloat()?({raised(383, 1)}):({raised(324, 1)});"
        f'else if({used("Quest7")})u._customBlock_Say("hi",c.randomInt(1,3));'
    )
    [key] = rows(ITEM_USES.read(parse(source).root_node, source), "items")
    assert key["item"] == "Quest120"
    assert [(one["slot"], one["quantity"]) for one in rows(key, "outcomes")] == [(383, 1.0), (324, 1.0)]
    assert [number(one, "chance") for one in rows(key, "outcomes")] == pytest.approx([0.22, 0.78])


def test_an_item_used_in_place_counts_its_loop() -> None:
    gems = (
        "for(i=0;10>i;)s=i++,a.engine.gameAttributes.h.DummyText2=\"PremiumGem\","
        "a.engine.gameAttributes.h.DummyNumber=1e3,q._customBlock_DropSomething(r,_,0,s);"
    )
    source = inventory(
        f"if({used('Quest71')}){{if(r=a.engine,_=c.randomFloatBetween(0,100),"
        "r.gameAttributes.h.DummyNumber=_,.01>a.engine.getGameAttribute(\"DummyNumber\"))"
        f"{gems}else for(i=0,m=c.randomInt(2,4);i<m;)s=i++,"
        'q._customBlock_DropSomething("PremiumGem",1,0,s)}'
    )
    [envelope] = rows(ITEM_USES.read(parse(source).root_node, source), "items")
    assert [(one["item"], one["quantity"], one["times"]) for one in rows(envelope, "outcomes")] == [
        ("PremiumGem", 1000.0, 10),
        ("PremiumGem", 1, {"random": "randomInt", "low": 2.0, "high": 4.0}),
    ]
    assert sum(number(one, "chance") for one in rows(envelope, "outcomes")) == pytest.approx(1)


def test_a_crossover_tier_folded_into_its_condition_is_read() -> None:
    source = (
        'w._customBlock_ActionBlock=function(e,i){if("GiveIdleSkillingReward"==e){'
        f"if({SLOT.format(n=121)}=1,0==U)for(var Y=0;10>Y;)q._customBlock_DropSomething(\"PremiumGem\",30,0,Y);"
        'else if(1==U)q._customBlock_DropSomething("CardPack3",1,0,0);'
        f"else if(8==U){{{SLOT.format(n=74)}=c.asNumber({SLOT.format(n=74)})+750,{SLOT.format(n=121)}=14}}"
        "}};"
    ).encode()
    tiers = rows(CROSSOVER_REWARDS.read(parse(source).root_node, source), "tiers")
    assert [(one["tier"], [(d["item"], d["quantity"], d["times"]) for d in rows(one, "drops")]) for one in tiers] == [
        (0, [("PremiumGem", 30, 10)]),
        (1, [("CardPack3", 1, 1)]),
        (8, []),
    ]
    assert (tiers[2]["raises"], tiers[2]["sets"]) == ({"74": 750.0}, {"121": 14})


def test_a_dig_kind_pays_by_the_server_fields() -> None:
    field = 'c.asNumber(u.getServerVarLoadString("EventFun").split(",")[{n}])'
    kind = f"Math.floor({field.format(n=4)}/1)"
    source = (
        "k._customBlock_Dig=function(){"
        f"if(0=={kind})for(e=0;25>e;)q._customBlock_DropSomething(\"PremiumGem\",Math.floor({field.format(n=5)}/25),0,e);"
        f"else 1=={kind}?({SLOT.format(n=325)}=Math.round(c.asNumber({SLOT.format(n=325)})+{field.format(n=5)})):"
        f'3=={kind}&&q._customBlock_DropSomething(""+x._customBlock_RunCodeOfType("Event_BoxDrop"),Math.floor({field.format(n=5)}/2))'
        "};"
    ).encode()
    record = table(DAILY_DIG.read(parse(source).root_node, source))
    assert record["kind_field"] == 4
    gems, plays, boxes = rows(record, "kinds")
    assert gems["drops"] == [{"item": "PremiumGem", "quantity": "Math.floor(EventFun[5]/25)", "times": 25}]
    assert plays["raises"] == {"325": "EventFun[5]"}
    assert boxes["drops"] == [{"item_from": "Event_BoxDrop", "quantity": "Math.floor(EventFun[5]/2)", "times": 1}]


def test_a_ribbon_on_the_shelf_is_the_1_04_form() -> None:
    shelf = (
        'a.engine.gameAttributes.h.DummyNumber2=15,e=0;28>e;){var i=e++;'
        'if(0==a.engine.getGameAttribute("Ribbon")[i]){a.engine.getGameAttribute("Ribbon")[i]=1;break}}'
    )
    chain = (
        "_event_Events:function(){var t=this;1==t._GenINFO[213]&&c.runLater(100,(function(e){"
        f"if(0==t._GenINFO[249])for(t._DN4=0,{raised(310, 15)},{shelf}"
        f"else 1==t._GenINFO[249]?(t._DN4=1,{raised(310, 5)}):(t._DN4=2,{raised(310, 1)})"
        "}))}"
    )
    source = screen(LIVE, f"{READS},{chain}")
    [ticket] = rows(EVENT_SCREEN.read(parse(source).root_node, source), "chains")
    assert [(one["row"], one["slots"], one["ribbons"]) for one in rows(ticket, "tiers")] == [
        (0, {"310": 15.0}, [15]),
        (1, {"310": 5.0}, []),
        (2, {"310": 1.0}, []),
    ]



def test_a_daily_gift_box_is_its_own_prize() -> None:
    gift = 'q._customBlock_ActionBlock("GiveGiftbox","_",0,0)'
    computed = 'q._customBlock_ActionBlock("GiveGiftbox","_",t._DN1,0)'
    chain = (
        "_event_Events:function(){var t=this;1==t._GenINFO[213]&&c.runLater(100,(function(e){"
        f"0==t._GenINFO[249]?(t._DN4=0,{raised(310, 10)},{gift},{gift}):"
        f"1==t._GenINFO[249]?(t._DN4=1,{raised(310, 5)},{computed}):(t._DN4=2,{raised(310, 1)})"
        "}))}"
    )
    source = screen(LIVE, f"{READS},{chain}")
    [ticket] = rows(EVENT_SCREEN.read(parse(source).root_node, source), "chains")
    assert [(one["gifts"], one["computed"]) for one in rows(ticket, "tiers")] == [
        ([[0, 0], [0, 0]], []),
        ([], [computed]),
        ([], []),
    ]

@pytest.fixture(scope="module")
def v122(cut: Callable[..., Version]) -> Version:
    return cut(1)


def test_the_box_drop_is_the_named_box(v122: Version) -> None:
    [box] = EventBoxDropRepo.load(v122).as_list
    assert (box.item_from, box.item, box.level_above) == ("Event_BoxDrop", "Quest109", 12)
    assert [one.item for one in box.tokens] == ["Quest111", "Quest114", "Quest119"]


def test_the_uses_sum_to_one(v122: Version) -> None:
    uses = ItemUseOutcomeRepo.load(v122).as_list
    for item in ("Quest71", "Quest120"):
        assert sum(one.chance or 0 for one in uses if one.used == item) == pytest.approx(1)
    key = [one for one in uses if one.used == "Quest120"]
    assert [one.account_slot for one in key] == [383, 324, 75]


def test_the_crossover_has_ten_tiers(v122: Version) -> None:
    tiers = CrossoverRewardFacts.load(v122).as_list
    assert [one.tier for one in tiers] == list(range(10))
    assert [(one.item, one.quantity, one.times) for one in tiers[5].drops] == [("PremiumGem", 50, 11)]


def test_the_dig_has_five_kinds(v122: Version) -> None:
    kinds = DailyDigFacts.load(v122).as_list
    assert [one.kind for one in kinds] == [0, 1, 2, 3, 4]
    assert kinds[2].raises == {"383": "EventFun[5]"}


def test_the_1_04c_ticket_carries_its_odds_and_ribbons(cut: Callable[..., Version]) -> None:
    prizes = [one for one in EventMinigamePrizeFacts.load(cut(0)).as_list if one.live]
    assert [one.chance_shown for one in prizes] == ["2.50%", "2.65%", "5.85%", "14.30%", "34.50%", "40.20%"]
    assert [one.ribbons for one in prizes[:2]] == [[15], [13]]
    assert prizes[0].items[0].item == "EquipmentNametag31"
