"""What a map asks about the player before it takes an actor out."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.scene_code.arrangement import find_scene_arrangement
from idleonwikibot.core.extract.scene_code.events import find_event
from idleonwikibot.core.extract.scene_code.questions import EVENT, Question


def bundle(statements: str, identifier: int = 3) -> bytes:
    """A map behaviour whose ``init`` holds these statements."""
    return (
        f'Hs.__name__="scripts.SceneEvents_{identifier}",'
        f"Hs.prototype=E(ea.prototype,{{init:function(){{{statements}}}}});"
    ).encode()


def gates(source: bytes, instance: int = 8, scene: int = 3) -> Any:
    return find_scene_arrangement(parse(source))[scene][instance].removed_when


def reading(**values: Any) -> Any:
    """A stand-in save that answers only what it is given."""

    def read(container: str, path: tuple[int | str, ...]) -> Any:
        return values.get(container + "".join(f".{one}" for one in path))

    return read


def test_a_removal_carries_the_question_it_hangs_on() -> None:
    source = bundle(
        '0==a.engine.getGameAttribute("OptionsListAccount")[249]'
        "&&c.getActor(8).disableActorDrawing()"
    )
    one = gates(source)[0]
    assert one.readable
    assert one.tests == (
        Question(container="OptionsListAccount", path=(249,), number=0.0, operator="=="),
    )


def test_a_question_about_a_map_reads_its_key_not_its_storage() -> None:
    # `getGameAttribute("NPCdialogue").h.Town_Marble` -- the `h` is the compiled
    # map's own storage and is not part of the path.
    source = bundle(
        '3>c.asNumber(a.engine.getGameAttribute("NPCdialogue").h.Town_Marble)'
        "&&c.getActor(8).recycleActor()"
    )
    one = gates(source)[0]
    assert one.tests[0].container == "NPCdialogue"
    assert one.tests[0].path == ("Town_Marble",)
    assert one.tests[0].operator == ">"


def test_the_comparison_turns_when_the_value_is_on_the_left() -> None:
    source = bundle(
        'c.asNumber(a.engine.getGameAttribute("TowerInfo")[7])<3'
        "&&c.getActor(8).recycleActor()"
    )
    assert gates(source)[0].tests[0].render() == "3 > TowerInfo[7]"


def test_a_question_that_calls_into_the_game_cannot_be_read() -> None:
    # One of the 32 distinct guards is a call rather than a value, and a
    # picture must not be decided by half a question.
    source = bundle(
        '0==m._customBlock_Windwalker("CompassTempest",0,0)'
        "&&c.getActor(8).disableActorDrawing()"
    )
    one = gates(source)[0]
    assert not one.readable
    assert one.holds(reading()) is None


def test_a_save_settles_the_question() -> None:
    source = bundle(
        '0==a.engine.getGameAttribute("OptionsListAccount")[249]'
        "&&c.getActor(8).disableActorDrawing()"
    )
    one = gates(source)[0]
    assert one.holds(reading(**{"OptionsListAccount.249": 0})) is True
    assert one.holds(reading(**{"OptionsListAccount.249": 1})) is False


def test_a_save_that_does_not_carry_the_value_answers_nothing() -> None:
    # Not False. "This account has not got that far" and "the question does not
    # hold" are different answers, and only one of them may hide an actor.
    source = bundle(
        '0==a.engine.getGameAttribute("OptionsListAccount")[249]'
        "&&c.getActor(8).disableActorDrawing()"
    )
    assert gates(source)[0].holds(reading()) is None


def test_two_questions_joined_must_both_hold() -> None:
    source = bundle(
        '0==a.engine.getGameAttribute("OptionsListAccount")[249]'
        '&&1==a.engine.getGameAttribute("QuestComplete").h.Krunk3'
        "&&c.getActor(8).disableActorDrawing()"
    )
    one = gates(source)[0]
    both = {"OptionsListAccount.249": 0, "QuestComplete.Krunk3": 1}
    assert one.holds(reading(**both)) is True
    assert one.holds(reading(**{**both, "QuestComplete.Krunk3": 0})) is False


def test_a_removal_outside_init_is_recorded_and_not_applied() -> None:
    # `GrasslandaTown` keeps its marble through `init` and `_event_Updating`
    # takes it away a frame later. The picture is the map as it loads.
    source = (
        b'Hs.__name__="scripts.SceneEvents_3",'
        b"Hs.prototype=E(ea.prototype,{init:function(){c.getActor(8).setY(9)},"
        b"_event_Updating:function(){1==this._HideMarble"
        b"&&c.recycleActor(c.getActor(8))}});"
    )
    one = find_scene_arrangement(parse(source))[3][8]
    assert one.drawn is True
    assert one.removed_maybe == ""
    assert one.removed_running == (("_event_Updating", "1==this._HideMarble"),)


def test_a_build_names_its_own_event_and_when_it_stops() -> None:
    # Both are literals compiled into the build. The deadline is recorded
    # and not used to decide whether the event is on: a build ships before
    # its event ends, and the archive's date says when a build was captured
    # rather than when it was live.
    source = (
        b'p._customBlock_eventStatus=function(){return"CropFun"=='
        b'u.getServerVarLoadString("EventActive")&&(1789974e6>c.asNumber('
        b'a.engine.getGameAttribute("NONdummies")[10]))?"On":"NahOff"};'
    )
    found = find_event(parse(source))
    assert found is not None
    assert found.name == "CropFun"
    assert found.until == 1789974e6


def test_a_build_with_no_event_says_so() -> None:
    assert find_event(parse(b"p._customBlock_other=function(){return 1};")) is None


def test_the_event_is_asked_about_as_the_calendar_not_the_account() -> None:
    # No save carries it, so it is given its own name and answered from the
    # build and the date its capture was taken.
    source = bundle(
        '"On"!=""+p._customBlock_eventStatus()&&c.getActor(8).recycleActor()'
    )
    one = gates(source)[0]
    assert one.readable
    assert one.tests[0].container == EVENT
    assert one.tests[0].render() == "the event is not running"
    assert one.holds(reading(**{EVENT: 0})) is True
    assert one.holds(reading(**{EVENT: 1})) is False
