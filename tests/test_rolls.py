"""The roll reader, on snippets written the way the minified bundle writes a roll.

Each test pins one shape the reader accepts and what it makes of it; the
comments say what a wrong reading would publish.
"""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.extract.account_tests import card_tests
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rolls.reader import RollReader
from idleonwikibot.core.extract.rolls.tested import (
    tested_statements as statements_selecting,
)

#: The engine attributes a roll writes, spelt as the bundle spells them.
ITEM = "a.engine.gameAttributes.h.DummyText2"
SET_DRAW = "a.engine.gameAttributes.h.DummyNumber"
DRAW = 'a.engine.getGameAttribute("DummyNumber")'
HELD = 'a.engine.getGameAttribute("DummyText2")'


def leaves(body: str, known: dict[str, str] | None = None) -> list[dict[str, Any]]:
    """The leaves of a function body written in the bundle's shape."""
    source = f"x.f=function(){{{body}}};".encode()
    tree = parse(source)
    function = tree.root_node.named_children[0].named_children[0].child_by_field_name("right")
    assert function is not None
    block = function.child_by_field_name("body")
    assert block is not None
    return RollReader(source, known).leaves(block)


def by_item(found: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {str(one["item"]): one for one in found}


def test_a_float_draw_divides_its_span() -> None:
    # randomFloatBetween(1,100) spans 99, so `20>` is 19/99, not 20/100: the
    # wiki's /100 figures are off by exactly this.
    found = by_item(
        leaves(
            f"var e=a.engine,t=c.randomFloatBetween(1,100);e.gameAttributes.h.DummyNumber=t,"
            f'20>{DRAW}?({ITEM}="A",{SET_DRAW}=2):({ITEM}="B",{SET_DRAW}=1)'
        )
    )
    assert found["A"]["chance"] == pytest.approx(19 / 99)
    assert found["A"]["quantity"] == 2
    assert found["B"]["chance"] == pytest.approx(80 / 99)


def test_a_whole_draw_counts_its_values() -> None:
    found = by_item(
        leaves(
            f"var r=a.engine,_=c.randomInt(1,100);r.gameAttributes.h.DummyNumber=_,"
            f'60>{DRAW}?{ITEM}="A":{ITEM}="B"'
        )
    )
    assert found["A"]["chance"] == pytest.approx(59 / 100)


def test_the_dialogue_boxs_timer_is_not_a_quantity() -> None:
    # The dialogue box reuses DummyNumber for its display time before the roll.
    found = leaves(
        f"{SET_DRAW}=25,"
        f"e=a.engine,t=c.randomFloatBetween(1,100),e.gameAttributes.h.DummyNumber=t,"
        f'50>{DRAW}?{ITEM}="A":{ITEM}="B"'
    )
    assert {one["quantity"] for one in found} == {None}


def test_a_family_member_test_is_a_pick_within_the_family() -> None:
    # Giving the substitution the whole family's chance would make one card
    # sixteen times as likely as the others.
    found = leaves(
        f"var r=a.engine,_=c.randomInt(1,100);r.gameAttributes.h.DummyNumber=_,"
        f'60>{DRAW}?(r=a.engine,_="CardsA"+Math.round(c.randomInt(0,15)),'
        f"r.gameAttributes.h.DummyText2=_):{ITEM}=\"CardsC16\","
        f'"CardsA15"=={HELD}&&({ITEM}="CardsA16")'
    )
    items = by_item(found)
    assert items["CardsA16"]["chance"] == pytest.approx(0.59 / 16)
    family = next(one for one in found if isinstance(one["item"], dict))
    assert family["item"]["except"] == ["CardsA15"]
    # A literal item cannot be CardsA15, so its path does not split.
    assert items["CardsC16"]["chance"] == pytest.approx(0.41)


def test_a_compound_guard_splits_into_its_cases() -> None:
    # `10>DN || cardsOwned` must not turn the whole arm into a state test: the
    # first case has a chance of its own.
    found = leaves(
        f"var r=a.engine,_=c.randomInt(1,100);r.gameAttributes.h.DummyNumber=_,"
        f'10>{DRAW}||4>lv()?{ITEM}="Z14":{ITEM}="Z0"'
    )
    unguarded = [one for one in found if one["item"] == "Z14" and not one["states"]]
    assert unguarded[0]["chance"] == pytest.approx(9 / 100)
    guarded = [one for one in found if one["item"] == "Z14" and one["states"]]
    assert guarded[0]["states"] == ["4>lv()"]


def test_a_draw_folded_into_a_condition_is_the_draw() -> None:
    # The minifier folds the draw into the `if`; reading the test without it
    # leaves the chain on no draw.
    found = by_item(
        leaves(
            f"if(e=a.engine,t=c.randomFloatBetween(1,100),e.gameAttributes.h.DummyNumber=t,"
            f'65>{DRAW})for(18>{DRAW}?{SET_DRAW}=2:{SET_DRAW}=1,{ITEM}="EP",o=0;o<1;)g=o++;'
            f'else {ITEM}="X"'
        )
    )
    assert found["X"]["chance"] == pytest.approx(35 / 99)
    assert sorted(one["quantity"] for one in leaves(
        f"if(e=a.engine,t=c.randomFloatBetween(1,100),e.gameAttributes.h.DummyNumber=t,"
        f'65>{DRAW})for(18>{DRAW}?{SET_DRAW}=2:{SET_DRAW}=1,{ITEM}="EP",o=0;o<1;)g=o++;'
    )) == [1, 2]


def test_a_state_override_keeps_its_test() -> None:
    found = leaves(
        f"var e=a.engine,t=c.randomFloatBetween(1,100);e.gameAttributes.h.DummyNumber=t,"
        f'50>{DRAW}?{ITEM}="A":{ITEM}="B",'
        f'500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25])&&({ITEM}="N")'
    )
    override = [one for one in found if one["item"] == "N"]
    assert override and all(one["states"] for one in override)


def test_the_branchs_own_trigger_settles() -> None:
    body = (
        f'"A"==this._TRIGGERtext?{ITEM}="a":"B"==this._TRIGGERtext&&({ITEM}="b"),'
        f'"B"==this._TRIGGERtext&&({ITEM}="b2")'
    )
    source = f"x.f=function(){{{body}}};".encode()
    tree = parse(source)
    function = tree.root_node.named_children[0].named_children[0].child_by_field_name("right")
    assert function is not None
    block = function.child_by_field_name("body")
    assert block is not None
    subject = "this._TRIGGERtext"
    statements = statements_selecting(block, source, subject, "B")
    found = RollReader(source, {subject: "B"}).leaves_of(statements)
    # The later override runs after the branch it overrides.
    assert [one["item"] for one in found] == ["b2"]


def test_a_summoning_branch_names_its_monster() -> None:
    found = leaves(
        '2==c.randomInt(1,2)?a.engine.gameAttributes.h.DummyText="crabcakeB":'
        'a.engine.gameAttributes.h.DummyText="shovelY",k._customBlock_CreateMonster(x)'
    )
    assert {one["monster"]: one["chance"] for one in found} == {"crabcakeB": 0.5, "shovelY": 0.5}
    assert all(one["spawns"] for one in found)


def test_a_second_roll_between_a_draw_and_its_thresholds_keeps_the_draw() -> None:
    # The Dungeon Card Pack's boss card: the draw, then `71<c.randomInt(1,100)`
    # picks which set of thresholds reads it.
    found = by_item(
        leaves(
            f"(r=a.engine,_=c.randomInt(1,100),r.gameAttributes.h.DummyNumber=_,"
            f'71<c.randomInt(1,100)?45>{DRAW}?{ITEM}="A":{ITEM}="B":25>{DRAW}?{ITEM}="C":{ITEM}="D")'
        )
    )
    assert found["A"]["chance"] == pytest.approx(0.29 * 44 / 100)
    assert found["D"]["chance"] == pytest.approx(0.71 * 76 / 100)


#: An account slot read the way the boxes read their opened counter.
OPENED = 'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25])'


def test_a_count_test_is_read_with_the_slot_on_the_left() -> None:
    # `400<=slot` is `slot >= 400`; read the other way round it would publish
    # "fewer than 400 opened" for the milestone band.
    found = leaves(
        f"var e=a.engine,t=c.randomFloatBetween(1,100);e.gameAttributes.h.DummyNumber=t,"
        f'400<={OPENED}?{ITEM}="N":{ITEM}="G"'
    )
    tests = {str(one["item"]): one["account_tests"] for one in found}
    assert tests["N"] == [{"slot": 25, "comparison": ">=", "value": 400}]
    # The failed test is negated: `!(400<=slot)` is `slot < 400`.
    assert tests["G"] == [{"slot": 25, "comparison": "<", "value": 400}]


#: A card's level read the way the packs read a boss card's.
CARD_LEVEL = 'x._customBlock_RunCodeOfTypeXforThingY("CardLv","wolfC")'


def test_a_card_level_test_is_read_with_the_card_on_the_left() -> None:
    assert card_tests([f"4>{CARD_LEVEL}", f"!(4>{CARD_LEVEL})", "3!=s"]) == [("wolfC", "<", 4), ("wolfC", ">=", 4)]


def test_a_test_of_any_other_shape_stays_text_only() -> None:
    found = leaves(
        f'5!=a.engine.getGameAttribute("CurrentMap")?{ITEM}="A":{ITEM}="B"'
    )
    assert all(one["states"] and one["account_tests"] == [] for one in found)


def test_a_merged_test_leaves_no_field_behind() -> None:
    # A test that decides nothing is merged away from `states`; its field must
    # go with it, or a page would print a band the outcome does not have.
    found = leaves(
        f"var e=a.engine,t=c.randomFloatBetween(1,100);e.gameAttributes.h.DummyNumber=t,"
        f'100<{OPENED}?({ITEM}="G",{SET_DRAW}=1):({ITEM}="G",{SET_DRAW}=1)'
    )
    assert [one["account_tests"] for one in found] == [[]]


def test_a_milestone_sets_its_slot_past_the_band() -> None:
    # The 400th basket's nametag sets the counter to 1001, which is what makes
    # the prize once-only.
    found = leaves(
        f"var e=a.engine,t=c.randomFloatBetween(1,100);e.gameAttributes.h.DummyNumber=t,"
        f'50>{DRAW}?{ITEM}="A":{ITEM}="B",'
        f"400<={OPENED}&&800>{OPENED}&&("
        f'a.engine.getGameAttribute("OptionsListAccount")[25]=1001,{ITEM}="N")'
    )
    milestone = [one for one in found if one["item"] == "N"]
    assert milestone
    assert all(one["account_settings"] == [{"slot": 25, "value": 1001}] for one in milestone)
    assert all(one["account_settings"] == [] for one in found if one["item"] != "N")


def test_a_spawning_loop_states_how_many_it_spawns() -> None:
    # The 2021 Beach Oyster draws 1 to 3 into the draw attribute, then loops
    # that many times, each pass spawning one monster; a reader that takes one
    # pass without the count publishes one monster per oyster.
    found = leaves(
        f"var e=a.engine,t=c.randomFloatBetween(1,100);e.gameAttributes.h.DummyNumber=t;"
        f"if(64>{DRAW}){SET_DRAW}=1;else {SET_DRAW}=2;"
        f"for(i=0,n=0|{DRAW};i<n;){{i++;"
        f'if(38>c.randomInt(1,100))a.engine.gameAttributes.h.DummyText="crabcakeB";'
        f'else a.engine.gameAttributes.h.DummyText="shovelY";'
        f"r._customBlock_CreateMonster(a.engine.getGameAttribute(\"DummyText\"),1,0)}}"
        f'{ITEM}="Pearl1";{SET_DRAW}=1'
    )
    assert sorted((one["monster"], one["spawn_count"]) for one in found) == [
        ("crabcakeB", 1),
        ("crabcakeB", 2),
        ("shovelY", 1),
        ("shovelY", 2),
    ]
    assert all(one["item"] == "Pearl1" and one["quantity"] == 1 for one in found)


def test_a_loop_that_spawns_nothing_states_no_count() -> None:
    found = leaves(f'for(o=0;o<3;)o++;{ITEM}="A"')
    assert "spawn_count" not in found[0]
