"""The event wheel's odds before the selector: its slices, read from where it lands."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.events.event_minigames import EVENT_SCREEN
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.repos.events.event_minigame_prize_facts import wheel_chances

SLOT = 'a.engine.getGameAttribute("OptionsListAccount")[{n}]'


def raised(slot: int, by: int) -> str:
    return f"{SLOT.format(n=slot)}={SLOT.format(n=slot)}+{by}"


#: Where the screen reads its lineup and its minigame: the purchase, and the test whether it may be left.
READS = (
    '_event_:function(){a.engine.getGameAttribute("OptionsListAccount")[310]=Math.round(c.asNumber('
    'a.engine.getGameAttribute("OptionsListAccount")[310])-c.asNumber(a.engine.getGameAttribute("CustomLists")'
    '.h.NinjaInfo[39][Math.round(2*c.asNumber(this._GenINFO[38][this._GenINFO[39]])+1)]))},'
    '_event_OwlEvent:function(){1==m._customBlock_Thingies("CanExitEventMinigame",this._GenINFO[213],0)&&(x=1)}'
)


def screen(methods: str) -> bytes:
    """The event screen as 1.00 writes it: the wheel, its odds drawn by the angle, no odds pushed."""
    pushed = {38: '"10 7".split(" ")', 213: "2"}
    init = "this._GenINFO=[];" + "".join(f"this._GenINFO.push({pushed.get(n, n)});" for n in range(214))
    return (
        'z["scripts.ActorEvents_670"]=ma,ma.__name__="scripts.ActorEvents_670",'
        f"ma.prototype=E(ta.prototype,{{init:function(){{{init}}},{READS},{methods}}});"
    ).encode()


#: Giftmas 2024's wheel (O2.24): seven slices over six slots.
ANGLES = (
    "2.5>=this._DN1?1:40.3>=this._DN1?2:110>=this._DN1?3:197.8>=this._DN1?4:"
    "345>=this._DN1?5:349.1>=this._DN1?0:360>=this._DN1?1:5"
)
SPIN = (
    "_spin:function(){this._DN1=this._GenINFO[144]-360*Math.floor(this._GenINFO[144]/360),"
    f"this._DN2={ANGLES},this._GenINFO[146]!=this._DN2&&(this._GenINFO[146]=this._DN2,x()),"
    # The same statement writes the scratch value elsewhere later on (O2.28).
    "this._DN2=7,this._GenINFO[60]=this._DN2}"
)
#: ``_DN2`` is scratch: another method writes it to another entry.
OTHER = "_other:function(){this._DN2=5,this._GenINFO[19]=this._DN2}"
PRIZES = (
    "_event_Kangaroo:function(){"
    f"0==this._GenINFO[146]?({raised(310, 10)}):1==this._GenINFO[146]?({raised(310, 5)}):"
    f"2==this._GenINFO[146]?({raised(310, 3)}):3==this._GenINFO[146]?({raised(310, 2)}):"
    f"4==this._GenINFO[146]?({raised(310, 1)}):({raised(310, 1)})}}"
)


def test_the_wheel_is_its_slices_and_the_slot_it_lands_in() -> None:
    source = screen(f"{SPIN},{OTHER},{PRIZES}")
    record = table(EVENT_SCREEN.read(parse(source).root_node, source))
    assert (record["selector"], record["odds"]) == (2, None)
    assert record["wheel"] == {
        "slot": 146,
        "slices": [
            [2.5, 1],
            [40.3, 2],
            [110.0, 3],
            [197.8, 4],
            [345.0, 5],
            [349.1, 0],
            [360.0, 1],
        ],
    }


def test_a_tiers_chance_is_its_share_of_the_turn() -> None:
    # The wiki's Giftmas 2024 table: 0.0114, 0.0372, 0.1050, 0.1936, 0.2439, 0.4089.
    source = screen(f"{SPIN},{PRIZES}")
    record = table(EVENT_SCREEN.read(parse(source).root_node, source))
    [chain] = rows(record, "chains")
    chances = wheel_chances(chain, table(record, "wheel"))
    assert chances is not None
    assert [round(one, 4) for one in chances] == [
        0.0114,
        0.0372,
        0.105,
        0.1936,
        0.2439,
        0.4089,
    ]
    assert sum(chances) == pytest.approx(1)


def test_statements_folded_before_a_tiers_test_are_not_the_test() -> None:
    # O2.30's first tier: "…,this._GenINFO[147]=2,0==this._GenINFO[146]".
    chain = {"tiers": [{"test": "x(1,2),this._GenINFO[147]=2,0==this._GenINFO[146]"}, {"test": None}]}
    assert wheel_chances(chain, {"slot": 146, "slices": [[90.0, 0], [360.0, 1]]}) == [0.25, 0.75]


def test_a_chain_paying_from_elsewhere_is_not_the_wheels() -> None:
    chain = {"tiers": [{"test": "0==this._GenINFO[249]"}, {"test": None}]}
    assert wheel_chances(chain, {"slot": 146, "slices": [[180.0, 0], [360.0, 1]]}) is None


def test_slices_short_of_a_full_turn_are_refused() -> None:
    short = SPIN.replace("360>=this._DN1?1:5", "300>=this._DN1?1:5")
    source = screen(f"{short},{PRIZES}")
    with pytest.raises(FactNotFound):
        EVENT_SCREEN.read(parse(source).root_node, source)
