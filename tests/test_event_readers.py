"""The readers of the event screen and the running event's state.

Each is checked on a snippet written the way the minified bundle writes it,
then the repositories on 1.22.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, block_body
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.events.event_minigames import EVENT_SCREEN
from idleonwikibot.facts.events.event_state import EVENT_NAMES, EVENT_STATUS, JACKPOT_PITY
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.events.event_minigame_prize_facts import EventMinigamePrizeFacts
from idleonwikibot.repos.events.event_shop_lineup_repo import EventShopLineupRepo
from idleonwikibot.repos.events.running_event_facts import RunningEventFacts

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
SCORED = (
    "_event_Events:function(){var n=this;1==n._GenINFO[213]&&(5<=s?"
    f'(n._DN4=0,{raised(310, 2)},u._customBlock_GiveItem("Coins",5)):(n._DN4=1,{raised(310, 1)}))}}'
)
LETTERED = (
    '_event_Deal:function(){4==this._GenINFO[213]&&(this._TRIGGEREDtext="l")},'
    '_event_Trig:function(){"l"==this._TRIGGEREDtext&&(9<=s?'
    f"(this._DN4=0,{raised(310, 3)}):(this._DN4=1,{raised(310, 1)}))}}"
)


def test_the_screen_reads_its_entries_by_push_position() -> None:
    source = screen(LIVE, f"{READS},{SCORED}")
    record = table(EVENT_SCREEN.read(parse(source).root_node, source))
    assert (record["lineup"], record["selector"], record["odds"]) == ([10, 7], 1, ["60%", "40%"])


def test_an_entry_never_read_back_is_refused() -> None:
    source = screen(LIVE, SCORED)
    with pytest.raises(FactNotFound):
        EVENT_SCREEN.read(parse(source).root_node, source)


def test_a_chain_is_tied_to_the_selector_around_it() -> None:
    source = screen(LIVE, f"{READS},{SCORED}")
    [chain] = rows(EVENT_SCREEN.read(parse(source).root_node, source), "chains")
    assert (chain["method"], chain["selector"], chain["trigger"]) == ("_event_Events", 1, None)
    best, last = rows(chain, "tiers")
    assert (best["test"], best["row"], best["slots"], best["items"]) == (
        "5<=s",
        0,
        {"310": 2.0},
        [["Coins", 5]],
    )
    assert (last["test"], last["row"], last["slots"]) == (None, 1, {"310": 1.0})


def test_a_lettered_chain_takes_the_selector_that_sets_its_letter() -> None:
    source = screen(LIVE, f"{READS},{LETTERED}")
    [chain] = rows(EVENT_SCREEN.read(parse(source).root_node, source), "chains")
    assert (chain["trigger"], chain["selector"]) == ("l", 4)


def test_the_status_keeps_each_epoch_with_its_comparison() -> None:
    source = (
        b"q._customBlock_eventStatus=function(){return "
        b'"CropFun"==u.getServerVarLoadString("EventActive")&&1789974e6>c.asNumber(T[10])?1:0};'
    )
    tree = parse(source)
    body = block_body(tree, source, "eventStatus")
    assert body is not None
    assert EVENT_STATUS.read(body, source) == {
        "server_keys": ["CropFun"],
        "epochs": [{"epoch": 1789974000000, "test": "1789974e6>c.asNumber(T[10])"}],
    }


def test_a_name_branch_of_two_keys_names_both() -> None:
    source = (
        b"q._customBlock_RunCodeOfType=function(e,t){"
        b'if("Event_Game_Name"==e)return"Singed_Cards";'
        b'if("Event_EndedSentence"==e||"Event_EndedSentence2"==e)return"Event_ends";return 0};'
    )
    tree = parse(source)
    body = block_body(tree, source, "RunCodeOfType")
    assert body is not None
    assert table(EVENT_NAMES.read(body, source))["names"] == {
        "Event_EndedSentence": "Event_ends",
        "Event_EndedSentence2": "Event_ends",
        "Event_Game_Name": "Singed_Cards",
    }


def test_the_pity_is_placed_in_a_static_block_of_its_behaviour() -> None:
    source = (
        'var w=function(e,t,i){ta.call(this,t)};z["scripts.ActorEvents_266"]=w,'
        'w.__name__="scripts.ActorEvents_266",w._customBlock_OnPlayStart4=function(){'
        f"{SLOT.format(n=344)}=59}};"
        'z["scripts.ActorEvents_670"]=ma,ma.__name__="scripts.ActorEvents_670",'
        "ma.prototype=E(ta.prototype,{_event_OwlEvent:function(){"
        f"{SLOT.format(n=344)}=Math.round({SLOT.format(n=344)}-1)}},"
        # Where the screen shows the plays left: the slot's own name.
        f'_event_5:function(){{this._DT1="Jackpot_Guaranteed_in_"+{SLOT.format(n=344)}+"_plays!"}}}});'
    ).encode()
    assert JACKPOT_PITY.read(parse(source).root_node, source) == {
        "starts": [{"value": 59, "set_in": "ActorEvents_266._customBlock_OnPlayStart4"}],
        "counts_down_in": ["ActorEvents_670._event_OwlEvent"],
    }


def test_the_running_event(cut_build: Version) -> None:
    [running] = RunningEventFacts.load(cut_build).as_list
    assert running.server_keys == ["CropFun"]
    assert running.names["Event_Game_Name"] == "Singed_Cards"
    assert running.names["Event_EndedSentence"] == running.names["Event_EndedSentence2"]
    assert [(one.value, one.set_in) for one in running.pity_starts] == [
        (59, "ActorEvents_266._customBlock_OnPlayStart4")
    ]


def test_the_lineup_names_its_upgrades(cut_build: Version) -> None:
    lineup = EventShopLineupRepo.load(cut_build).as_list
    assert [one.upgrade_index for one in lineup[:4]] == [10, 7, 53, 30]
    assert lineup[0].upgrade == "Storage Chest"


def test_the_live_minigame_alone_carries_odds(cut_build: Version) -> None:
    prizes = EventMinigamePrizeFacts.load(cut_build).as_list
    live = [one for one in prizes if one.live]
    assert {one.minigame for one in live} == {4}
    assert all(one.chance is not None for one in live)
    assert all(one.chance is None for one in prizes if not one.live)
