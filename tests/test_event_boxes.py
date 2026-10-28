"""The event box reader's counter, on a snippet written the way the bundle writes a box,
then the boxes of the builds that ran an edition.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.events.event_boxes import EVENT_BOXES
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.events.event_box_facts import EventBoxFacts

OPENED = 'a.engine.getGameAttribute("OptionsListAccount")[25]'
ITEM = "a.engine.gameAttributes.h.DummyText2"
DRAW = 'a.engine.getGameAttribute("DummyNumber")'


def inventory(branch: str) -> bytes:
    """ActorEvents_38 dispatching one box to ``_customEvent_OpenEventBox2``."""
    dispatch = (
        'if("Quest109"==""+h.string(a.engine.getGameAttribute("InventoryOrder")'
        '[0|this._ItemDragID]))this._TRIGGERtext="OpenCropfallBasket",'
        "this._customEvent_OpenEventBox2();"
    )
    return (
        'z["scripts.ActorEvents_38"]=ma,ma.__name__="scripts.ActorEvents_38",'
        f"ma.prototype=E(ta.prototype,{{_use:function(){{{dispatch}}},"
        f'_customEvent_OpenEventBox2:function(){{"OpenCropfallBasket"==this._TRIGGERtext'
        f"&&({branch})}}}});"
    ).encode()


def counter(branch: str) -> object:
    source = inventory(branch)
    boxes = rows(EVENT_BOXES.read(parse(source).root_node, source), "boxes")
    assert [box["box"] for box in boxes] == ["Quest109"]
    return boxes[0]["counter"]


ROLL = (
    "e=a.engine,t=c.randomFloatBetween(1,100),e.gameAttributes.h.DummyNumber=t,"
    f'20>{DRAW}?{ITEM}="PremiumGem":{ITEM}="Gfoodcoupon"'
)
RAISE = f"{OPENED}=Math.round(c.asNumber({OPENED})+1)"


def test_a_box_raised_before_its_roll_counts_itself() -> None:
    # The raise comes first, so `400<=slot` in an outcome is the 400th box;
    # read as after the roll, every band would be off by one.
    assert counter(f"{RAISE},{ROLL}") == {"slot": 25, "before_roll": True}


def test_a_raise_after_the_roll_is_said_to_be() -> None:
    assert counter(f"{ROLL},{RAISE}") == {"slot": 25, "before_roll": False}


def test_a_box_raising_no_slot_has_no_counter() -> None:
    assert counter(ROLL) is None


def test_every_edition_box_counts_in_slot_25_before_its_roll(
    cut: Callable[..., Version],
) -> None:
    # The boxes the edition pages draw, each on the build that ran it.
    editions = {
        "1.02": "Quest109",
        "1.04c": "Quest113",
        "1.07": "Quest40",
        "1.09a": "Quest117",
        "1.14a": "Quest85",
        "1.19b": "Quest49",
        "1.22": "Quest109",
    }
    for label, box in editions.items():
        rows = [row for row in EventBoxFacts.load(cut(label)).as_list if row.box == box]
        assert rows, (label, box)
        assert {(row.counter.slot, row.counter.before_roll) for row in rows if row.counter} == {
            (25, True)
        }, (label, box)


def test_a_box_dispatched_by_and_is_read() -> None:
    # The Spirit Card Pack is the last of a chain of conditionals, dispatched
    # as `"CardPack7"==item && (trigger, open)`; reading only the `if` and `?:`
    # forms left it with no roll.
    dispatch = (
        '"CardPack6"==""+h.string(a.engine.getGameAttribute("InventoryOrder")[0|this._ItemDragID])'
        '?(this._TRIGGERtext="OpenW5Pack",this._customEvent_OpenEventBox()):'
        '"CardPack7"==""+h.string(a.engine.getGameAttribute("InventoryOrder")[0|this._ItemDragID])'
        '&&(this._TRIGGERtext="OpenW6Pack",this._customEvent_OpenEventBox());'
    )
    source = (
        'z["scripts.ActorEvents_38"]=ma,ma.__name__="scripts.ActorEvents_38",'
        f"ma.prototype=E(ta.prototype,{{_use:function(){{{dispatch}}},"
        '_customEvent_OpenEventBox:function(){"OpenW5Pack"==this._TRIGGERtext&&(' + ROLL + ');'
        '"OpenW6Pack"==this._TRIGGERtext&&(' + ROLL + ')}});'
    ).encode()
    boxes = rows(EVENT_BOXES.read(parse(source).root_node, source), "boxes")
    assert sorted((box["box"], box["trigger"]) for box in boxes) == [
        ("CardPack6", "OpenW5Pack"), ("CardPack7", "OpenW6Pack")]


def rules(body: str) -> object:
    """The box's rules, its open function's body being ``body``."""
    source = inventory("0").replace(b'"OpenCropfallBasket"==this._TRIGGERtext&&(0)', body.encode())
    boxes = rows(EVENT_BOXES.read(parse(source).root_node, source), "boxes")
    return boxes[0]["rules"]


def test_a_replacing_prize_is_read_from_its_three_tests() -> None:
    body = (
        'if("OpenCropfallBasket"==this._TRIGGERtext){'
        "if(0==(c.asNumber(n))%5)o=400>(c.asNumber(n));else o=!1;"
        "if(o||1==c.randomInt(1,1e3)){if(2>c.randomInt(1,0|Math.max(400-2*(c.asNumber(n)),30))){"
        f'n=n+1;{ITEM}="EquipmentHats60"}}}}else {ITEM}="Timecandy1"}}'
    )
    assert rules(body) == {
        "rare": {"item": "EquipmentHats60", "every": 5, "below": 400, "one_in": 1000, "hits": 1,
                 "base": 400.0, "step": 2.0, "floor": 30.0, "adds": 1},
        "spawned": {},
    }


def test_a_spawned_monsters_stats_are_read_from_the_level() -> None:
    body = (
        'if("OpenCropfallBasket"==this._TRIGGERtext){'
        's=a.engine.getGameAttribute("MonsterDefinitionsGET"),e=s.h.slimeR,'
        't=Math.floor(Math.pow(c.asNumber(a.engine.getGameAttribute("Lv0")[0]),2.4)),e.h.MonsterHPTotal=t,'
        't=Math.floor(3.5*Math.pow(c.asNumber(a.engine.getGameAttribute("Lv0")[0]),1.15)),e.h.ExpGiven=t}'
    )
    assert rules(body) == {
        "rare": None,
        "spawned": {"hp": {"add": 0.0, "mul": 1.0, "power": 2.4}, "exp": {"add": 0.0, "mul": 3.5, "power": 1.15}},
    }
