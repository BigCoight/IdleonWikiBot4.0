"""A save slot measured against a call the game's author named, at one index."""

from __future__ import annotations

from idleonwikibot.core.extract.compared import find_comparisons
from idleonwikibot.core.extract.locate import parse

#: The serialiser call that puts a container in the save file. The route only
#: reaches containers the game actually saves, so every fixture needs one.
SAVED = b'u.addSaveEntryList("TowInf",a.engine.getGameAttribute("TowerInfo"));'


def routes(source: bytes) -> list[tuple[str, str, str | None, int, int]]:
    found = find_comparisons(parse(SAVED + source))
    return [
        (one.container, one.call, one.key, one.offset, len(one.sites))
        for one in found.found
    ]


def strides(source: bytes) -> dict[tuple[str, str, str | None, int], int]:
    return find_comparisons(parse(SAVED + source)).strided


def test_a_slot_measured_against_a_named_block_at_the_same_index_is_found() -> None:
    # The whole route, from `ConstructionRoom`. `save.TowerInfo[66 + i]` is
    # measured against the i-th tower's build requirement, in one expression.
    source = (
        b'x=c.asNumber(a.engine.getGameAttribute("TowerInfo")[66+i])'
        b'>=p._customBlock_WorkbenchStuff("TowerBuildReq",i,0)'
    )
    assert routes(source) == [("TowerInfo", "WorkbenchStuff", "TowerBuildReq", 66, 1)]


def test_the_offset_is_part_of_the_key() -> None:
    # `TowerInfo` is measured against `TowerBuildReq` at 66 and `CogBuildReq` at
    # 62, and those are facts about two different runs of slots. Folding them
    # into one entry would say the container is measured against both and lose
    # which part of it is measured against which.
    source = (
        b'x=c.asNumber(a.engine.getGameAttribute("TowerInfo")[66+i])'
        b'>=p._customBlock_WorkbenchStuff("TowerBuildReq",i,0);'
        b'y=c.asNumber(a.engine.getGameAttribute("TowerInfo")[62+i])'
        b'>=p._customBlock_WorkbenchStuff("CogBuildReq",i,0)'
    )
    assert sorted(routes(source)) == [
        ("TowerInfo", "WorkbenchStuff", "CogBuildReq", 62, 1),
        ("TowerInfo", "WorkbenchStuff", "TowerBuildReq", 66, 1),
    ]


def test_an_index_built_out_of_the_argument_by_anything_else_is_refused() -> None:
    # `save.StampLevel[e / 1000]` beside `StampDetails(e)`: the call is indexed
    # by `e` and the slot is indexed by what was done to `e` afterwards. This is
    # the test that carries the route -- on 1.20d it rejects 113 of the 869
    # sites reaching it, and every one of the 19 route pairs it rejects
    # outright reads this way.
    source = (
        b'u.addSaveEntryList("SL",a.engine.getGameAttribute("StampLevel"));'
        b'x=c.asNumber(a.engine.getGameAttribute("StampLevel")[e/1e3])'
        b"+k._customBlock_StampDetails(e)"
    )
    assert routes(source) == []


def test_an_index_reading_a_table_at_the_shared_name_is_refused() -> None:
    # `save.OptionsListAccount[388 + ArcaneUpg[row][3]]` beside
    # `ArcaneType("ArcaneUpgCost", row)`. The slot number is a value out of the
    # table, not the row number, so the two are indexed by different things
    # however clearly they share a sub-expression.
    source = (
        b'u.addSaveEntryList("OptLacc",a.engine.getGameAttribute("OptionsListAccount"));'
        b'x=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")'
        b'[388+c.asNumber(a.engine.getGameAttribute("CustomLists").h.ArcaneUpg[i][3])])'
        b'-p._customBlock_ArcaneType("ArcaneUpgCost",i)'
    )
    assert routes(source) == []


def test_a_haxe_cast_round_the_index_is_seen_through() -> None:
    # The compiler writes `Math.round` round most of its indexes. Left on, 146
    # of the 163 index expressions that look unrelated to the call beside them
    # stay unrelated, and all 146 are pairings the route should keep.
    source = (
        b'x=c.asNumber(a.engine.getGameAttribute("TowerInfo")[Math.round(66+i)])'
        b'>=p._customBlock_WorkbenchStuff("TowerBuildReq",i,0)'
    )
    assert routes(source) == [("TowerInfo", "WorkbenchStuff", "TowerBuildReq", 66, 1)]


def test_a_literal_shared_side_is_not_evidence_of_anything() -> None:
    # `Breeding("TerritoryID", …)` appears inside the index *and* beside it, and
    # what they share is the string. Four of the nineteen measured false
    # positives matched on a literal like this before the test was added.
    source = (
        b'u.addSaveEntryList("Pets",a.engine.getGameAttribute("Pets"));'
        b'x=a.engine.getGameAttribute("Pets")'
        b'[s+(27+4*p._customBlock_Breeding("TerritoryID","0",n,42))]'
        b'+p._customBlock_Breeding("TerritoryID","0",n,42)'
    )
    assert routes(source) == []


def test_a_call_the_game_did_not_name_is_not_the_other_side() -> None:
    # Without the `_customBlock_` test the route reports 535 route pairs rather
    # than 117, the difference being engine plumbing -- `asNumber`, `round`,
    # `getGameAttribute` -- read at the index because everything near an index
    # is.
    source = b'x=a.engine.getGameAttribute("TowerInfo")[66+i]+c.asNumber(i)'
    assert routes(source) == []


def test_two_reads_in_one_statement_but_not_one_expression_are_proximity() -> None:
    # The same test the paired-index route makes, and for the same reason:
    # sharing a statement block is sharing a neighbourhood.
    source = (
        b'function f(){a.engine.getGameAttribute("TowerInfo")[66+i]=1;'
        b'y=p._customBlock_WorkbenchStuff("TowerBuildReq",i,0)}'
    )
    assert routes(source) == []


def test_a_container_the_game_never_saves_is_not_compared() -> None:
    # The same guard decision 234 put on the paired index. Without it the route
    # measures the engine's scratch state against whatever is computed beside it.
    source = (
        b'x=c.asNumber(a.engine.getGameAttribute("DummyList")[66+i])'
        b'>=p._customBlock_WorkbenchStuff("TowerBuildReq",i,0)'
    )
    assert routes(source) == []


def test_a_multiplied_index_is_a_stride_and_is_counted_not_kept() -> None:
    # `save.ForgeItemOrder[3 * t]` against `ForgeInterval(t)` is true and is a
    # different claim: every third slot rather than the slot at an offset. Kept
    # in one list it would describe a block that does not exist.
    source = (
        b'u.addSaveEntryList("FIO",a.engine.getGameAttribute("ForgeItemOrder"));'
        b'x=a.engine.getGameAttribute("ForgeItemOrder")[3*t]'
        b"+p._customBlock_ForgeInterval(t)"
    )
    assert routes(source) == []
    assert strides(source) == {("ForgeItemOrder", "ForgeInterval", None, 3): 1}


def test_a_descending_index_is_refused() -> None:
    # `k - i` walks the slots backwards, so a run of the call's arguments is not
    # a run of slots and an offset recorded for it would be wrong at both ends.
    source = (
        b'x=c.asNumber(a.engine.getGameAttribute("TowerInfo")[66-i])'
        b'>=p._customBlock_WorkbenchStuff("TowerBuildReq",i,0)'
    )
    assert routes(source) == []


def test_the_evidence_quotes_the_index_and_the_call() -> None:
    # A reader confirms one of these by opening the bundle at the offset, so the
    # evidence has to be in the game's own spelling and say how many sites.
    source = (
        b'x=c.asNumber(a.engine.getGameAttribute("TowerInfo")[66+i])'
        b'>=p._customBlock_WorkbenchStuff("TowerBuildReq",i,0)'
    )
    found = find_comparisons(parse(SAVED + source)).found
    assert found[0].evidence == (
        "the game reads `save.TowerInfo[66 + i]` and calls "
        '`WorkbenchStuff("TowerBuildReq")` on `i` in one expression, once'
    )
    assert found[0].sites[0].index == "66+i"
