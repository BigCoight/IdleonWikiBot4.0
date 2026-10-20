"""The calls the unread-rows finder reads from a bundle."""

from __future__ import annotations

from idleonwikibot.core.bonuses.unread_rows import calls


def test_a_call_reads_its_literal_arguments_and_marks_the_rest() -> None:
    code = b'x=m._customBlock_Thingies("ClamWorkBonus",2,0)+m._customBlock_Thingies("ClamWorkBonus",e,.5)'
    found = [one.args for one in calls(code, {"Thingies"})]
    assert found == [("ClamWorkBonus", 2, 0), ("ClamWorkBonus", None, 0.5)]


def test_only_the_named_blocks_are_read_and_brackets_nest() -> None:
    code = b'm._customBlock_Other(1)+m._customBlock_Pick("a,b",f(1,2),[3])'
    assert [one.args for one in calls(code, {"Pick"})] == [("a,b", None, None)]
