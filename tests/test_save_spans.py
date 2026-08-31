"""A dossier per run of save slots, made only of what the bundle says."""

from __future__ import annotations

import re

from idleonwikibot.core.tools.saves.save_span_report import render
from idleonwikibot.core.tools.saves.save_spans import Dossier, Survey, survey

#: A container the serialiser saves, walked twice by a counted loop, with the
#: second run measured against a block the game names. Small enough to read and
#: complete enough to exercise every clause a dossier can carry.
BUNDLE = (
    b'u.addSaveEntryList("TowInf",a.engine.getGameAttribute("TowerInfo"));'
    b"v._customBlock_WhenUPressPlayButton=function(){"
    b'for(t=0;27>t;)a.engine.getGameAttribute("TowerInfo")[t++]=-1;'
    b"for(i=0;27>i;)"
    b'x=c.asNumber(a.engine.getGameAttribute("TowerInfo")[66+i])'
    b'>=p._customBlock_WorkbenchStuff("TowerBuildReq",i,0),i++}'
)


def one(container: str, first: int) -> Dossier:
    found = survey(BUNDLE)
    return next(
        row
        for row in found.dossiers
        if row.container == container and row.first == first
    )


def test_a_run_carries_the_function_the_developer_named() -> None:
    # A run has no name, so the developer's word for the place it is walked is
    # the whole of what a reader has to go on.
    assert one("TowerInfo", 66).functions == (("_customBlock_WhenUPressPlayButton", 1),)


def test_a_run_carries_what_its_slots_are_measured_against() -> None:
    compared = one("TowerInfo", 66).compared
    assert [where.spelled for where in compared] == ['WorkbenchStuff("TowerBuildReq")']


def test_a_comparison_at_another_offset_does_not_reach_this_run() -> None:
    # The offset is what makes a comparison a fact about *this* run rather than
    # about somewhere else in the container. Without the test every run of
    # `TowerInfo` would carry every call any part of it is measured against.
    assert one("TowerInfo", 0).compared == ()


def test_a_run_carries_the_constants_written_into_it() -> None:
    # `-1` says the slots are cleared and says nothing about what they hold when
    # they are not, which is why the value is quoted rather than read.
    assert one("TowerInfo", 0).constants == ("-1",)


def test_a_run_with_nothing_says_so_rather_than_being_left_out() -> None:
    source = (
        b'u.addSaveEntryList("MA",a.engine.getGameAttribute("MonsterAlive"));'
        b'init=function(){for(t=1;9>t;)a.engine.getGameAttribute("MonsterAlive")[t++]=0}'
    )
    found = survey(source)
    empty = found.with_nothing
    assert [row.key for row in empty] == ["save.MonsterAlive[1..8]"]
    assert empty[0].anonymous == 1
    assert "No function the developer named" in render(found, "test")


def test_the_report_states_the_ceiling_before_anything_else() -> None:
    # A page that opened with the findings and mentioned at the bottom how many
    # runs have nothing would have answered a different question.
    text = render(survey(BUNDLE), "test")
    assert text.index("## The ceiling") < text.index("## The block partition")
    assert text.index("## The ceiling") < text.index("## The runs")


def test_no_run_is_given_a_name_by_anything_here() -> None:
    # The whole discipline of the page. Every clause is a quote, and a `Dossier`
    # has nowhere to put a name that a route worked out -- only one a person
    # wrote into the overrides.
    assert not hasattr(Dossier, "name")
    assert not any(row.recorded for row in survey(BUNDLE).dossiers)


def test_the_partition_and_its_gaps_reach_the_page() -> None:
    text = render(survey(BUNDLE), "test")
    assert "[0..26] [66..92]" in text
    assert re.search(r"27\.\.65 \(\d+/39 spelled\)", text)


def test_a_strided_correspondence_is_reported_apart_from_the_route() -> None:
    # `ForgeItemOrder[3 * t]` against `ForgeInterval(t)` is true and is a
    # different claim. Folded into the route it would describe a block that does
    # not exist; dropped, a real correspondence would go unrecorded.
    source = (
        b'u.addSaveEntryList("FIO",a.engine.getGameAttribute("ForgeItemOrder"));'
        b'x=a.engine.getGameAttribute("ForgeItemOrder")[3*t]'
        b"+p._customBlock_ForgeInterval(t)"
    )
    found = survey(source)
    assert found.strided == {("ForgeItemOrder", "ForgeInterval", None, 3): 1}
    assert "At a stride rather than an offset" in render(found, "test")


def test_a_block_is_striped_only_where_a_second_block_shares_its_width() -> None:
    # One block the width of the table is a size coincidence -- 127 asset
    # families matched a row count exactly and nearly all of it meant nothing.
    # Two blocks of that width in one container is the container holding those
    # rows twice.
    survey_ = Survey(version="test")
    assert not survey_.dossiers
    assert not any(row.striped for row in survey(BUNDLE).dossiers)
