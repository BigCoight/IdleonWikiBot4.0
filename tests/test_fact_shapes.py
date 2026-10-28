"""Fact shapes: patterns with typed holes, matched exactly once, and chains run."""

from __future__ import annotations

import json
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, Record, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.facts.shapes.anchors import Literal, Name, canonical_of
from idleonwikibot.facts.shapes.chain import Chain
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.facts.shapes.holes import Cases, Chance, Int, Words
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_1.anvil.anvil_points import ANVIL_POINT_COSTS
from idleonwikibot.facts.world_3.construction.tiny_cog_roll import TINY_COG_ROLL

#: The Tiny Cog roll as 1.23 writes it, cut to the function that holds it.
ROLL = (
    "r.prototype._event_Every1sec=function(){var s,i,d,_,o;"
    "if(-1!=a.engine.getGameAttribute(\"DummyNumber\")){"
    "for(s=a.engine,i=Math.floor(Math.min(2,c.randomFloat()+(m._customBlock_ResearchStuff(\"Grid_Bonus\",69,0)"
    "+q._customBlock_JellyOperation(\"RoG_BonusQTY\",29,0))/100)),s.gameAttributes.h.DummyNumber2=i,d=0,_=Math.round(9+q._customBlock_MenagerieStuff(\"UnlockOwned\",21,0));"
    "d<_&&(o=d++,.5>c.randomFloat());)i=a.engine,s=Math.round(a.engine.getGameAttribute(\"DummyNumber2\")+1),"
    "i.gameAttributes.h.DummyNumber2=s;"
    "a.engine.getGameAttribute(\"CogOrder\")[0|a.engine.getGameAttribute(\"DummyNumber\")]=\"CogSm\""
    "+h.string(a.engine.getGameAttribute(\"Number2Letter\")[c.randomInt(0,2)])"
    "+Math.max(0,Math.min(10,a.engine.getGameAttribute(\"DummyNumber2\")))}};"
)

#: What the roll reads as on 1.23, from the code above by eye.
EXPECTED = {
    "startCap": 2, "gridBonus": 69, "jellyBonus": 29, "climbs": 9, "climbUnlock": 21,
    "climbChance": 0.5, "kinds": 3, "tierCap": 10,
}  # fmt: skip


def read(fact: Any, source: str) -> tuple[dict[str, Any], dict[str, str]]:
    raw = source.encode()
    records, refused = read_facts(parse(raw), raw, (fact,))
    return dict(records), refused


def test_the_tiny_cog_roll_reads_from_its_code() -> None:
    records, refused = read(TINY_COG_ROLL, ROLL)
    assert refused == {}
    assert records["tiny_cog_roll"] == EXPECTED
    # `_customblocks.json` keeps a record's keys in the order read, so the
    # order is part of the bytes the old reader wrote.
    assert list(records["tiny_cog_roll"]) == list(EXPECTED)


def test_a_renamed_and_reordered_build_still_reads() -> None:
    # Receivers renamed (m, q, c -> x, zz, u), the sum's terms swapped, and the
    # loop test written the other way round: the same code to the game.
    rebuilt = (
        ROLL.replace("m._customBlock_ResearchStuff", "zz._customBlock_ResearchStuff")
        .replace(
            '(zz._customBlock_ResearchStuff("Grid_Bonus",69,0)+q._customBlock_JellyOperation("RoG_BonusQTY",29,0))',
            '(x._customBlock_JellyOperation("RoG_BonusQTY",29,0)+zz._customBlock_ResearchStuff("Grid_Bonus",69,0))',
        )
        .replace("9>d&&(_=d++,.5>c.randomFloat())", "d<9&&(_=d++,u.randomFloat()<.5)")
    )
    assert rebuilt != ROLL
    records, refused = read(TINY_COG_ROLL, rebuilt)
    assert refused == {}
    assert records["tiny_cog_roll"] == EXPECTED


def test_a_removed_term_refuses_naming_its_hole_and_the_nearest_code() -> None:
    without = ROLL.replace('+q._customBlock_JellyOperation("RoG_BonusQTY",29,0)', "")
    _records, refused = read(TINY_COG_ROLL, without)
    why = refused["tiny_cog_roll"]
    assert "holes not found: jellyBonus;" in why
    assert 'nearest at byte' in why and 'ResearchStuff("Grid_Bonus", 69, 0)' in why


def test_a_piece_matching_twice_refuses_naming_both() -> None:
    shape = Pieces(pieces=('f("x", $n)',), holes={"n": Int(0, 9)}, anchor=Literal("x"))
    raw = b'function g(){f("x",1);f("x",2)}'
    with pytest.raises(FactNotFound, match=r"matches 2 times.*n \(1 / 2\)"):
        shape(parse(raw).root_node, raw)


def test_a_hole_out_of_its_range_refuses_naming_the_hole() -> None:
    # A tier where a chance was is a refusal, not a chance of 9.
    shape = Pieces(pieces=("$p > c.randomFloat()",), holes={"p": Chance()})
    raw = b"9>c.randomFloat()"
    with pytest.raises(FactNotFound, match="hole p holds 9 is not a chance"):
        shape(parse(raw).root_node, raw)


def test_a_packed_list_hole_reads_the_list() -> None:
    shape = Pieces(pieces=('$names.split(" ")[$_]',), holes={"names": Words()})
    raw = b'x="PEARL_VALUE CLAM_COMRADES".split(" ")[0|t]'
    assert shape(parse(raw).root_node, raw) == {"names": ["PEARL_VALUE", "CLAM_COMRADES"]}


def test_a_hole_with_no_type_is_refused_at_declaration() -> None:
    with pytest.raises(ValueError, match="holes without a type"):
        Pieces(pieces=("f($a, $b)",), holes={"a": Int(0, 1)})


def chain_of(source: str) -> Any:
    raw = source.encode()
    return Chain()(parse(raw).root_node.named_children[0].named_children[0], raw)


def test_a_threshold_chain_reads_by_running_it() -> None:
    record = chain_of('5>P?"A":15>P?"B":"C"')
    assert record == {
        "reads": "P",
        "steps": [
            {"below": 5.0, "value": "A"},
            {"below": 15.0, "value": "B"},
            {"below": None, "value": "C"},
        ],
    }


def test_a_chain_rewritten_with_the_same_behaviour_reads_the_same() -> None:
    assert chain_of('P>=15?"C":P<5?"A":"B"') == chain_of('5>P?"A":15>P?"B":"C"')


def test_a_test_that_does_not_change_the_value_is_not_a_step() -> None:
    # `12>P||16>P` is one band below 16; 12 is a number, not a step.
    assert chain_of('12>P||16>P?"A":"B"')["steps"] == [
        {"below": 16.0, "value": "A"},
        {"below": None, "value": "B"},
    ]


def test_a_chain_testing_two_terms_is_refused() -> None:
    with pytest.raises(FactNotFound, match="compares 2 terms"):
        chain_of('5>A[2]?"G1":15>B[2]?"G2":"G3"')


def test_a_step_no_literal_names_is_refused() -> None:
    # The arm's threshold is computed, so the chain changes value at 15 while
    # its literals say 5 and 30.
    with pytest.raises(FactNotFound, match="a step no literal names"):
        chain_of('5>P?"A":3*10/2>P?"B":30>P?"C":"D"')


@pytest.mark.archive
def test_the_migrated_facts_read_their_builds_as_their_old_readers_did() -> None:
    # The values the matched chain gave on 1.22; the shape must give them byte
    # for byte. The Tiny Cog roll reads 1.23's code (its loop limit changed), so
    # only the 1.23 snippet above holds it.
    archive = Archive()
    try:
        source = archive.read_bundle(archive.by_label("1.22").entry.sha256)
    except (KeyError, MissingArtefact) as error:
        pytest.skip(f"1.22's bundle is not archived here: {error}")
    records, refused = read_facts(parse(source), source, (ANVIL_POINT_COSTS,))
    assert refused == {}
    steps = json.loads(json.dumps(records["anvil_point_costs"]))["steps"]
    assert steps[:3] == [
        {"below": 5.0, "value": "Grasslands1"},
        {"below": 15.0, "value": "Grasslands2"},
        {"below": 25.0, "value": "Grasslands3"},
    ]


def test_a_shaped_fact_can_be_a_key() -> None:
    # The published repositories are cached by their fact; a shape holding a
    # dict of holes must still hash, as a reader function does.
    assert {TINY_COG_ROLL: 1}[TINY_COG_ROLL] == 1


def test_a_chain_in_two_places_is_told_apart_by_the_code_around_it() -> None:
    # The Birthday gift's bands give strings other chains give too; the chain
    # is the one in the function that tests "Gift". Its arms assign, and the
    # value is what each assigns.
    raw = (
        b'function other(){x=4>N?"ResetFrag":"Timecandy1"}'
        b'function ani(){if("Gift"==this._Ani)c.runLater(450,function(){'
        b'4>a.engine.getGameAttribute("DummyNumber")?a.engine.gameAttributes.h.DummyText="ResetFrag"'
        b':a.engine.gameAttributes.h.DummyText="PremiumGem"})}'
    )
    root = parse(raw).root_node
    with pytest.raises(FactNotFound, match="sits in 2 threshold chains"):
        Chain(anchor=Literal("ResetFrag"))(root, raw)
    assert table(Chain(anchor=Literal("Gift"), holds="ResetFrag")(root, raw))["steps"] == [
        {"below": 4.0, "value": "ResetFrag"},
        {"below": None, "value": "PremiumGem"},
    ]


#: A screen that reads an upgrade's text by its place ``s`` and fills its marks.
FILLED = (
    'function draw(){var s=0;for(;5>s;)this._DT1=""+h.string(a.engine.getGameAttribute("CustomLists").h.Up[s][5]),'
    '2==s||3==s?this._DT1=y.replace(this._DT1,"$",""+(1e6>q._customBlock_Up("Cap",s,0)'
    '?q._customBlock_Comma(q._customBlock_Up("Cap",s,0)):"many")):'
    '4==s&&(this._DT1=y.replace(y.replace(this._DT1,"}","x"),"$",""+a.engine.getGameAttribute("Spelunk")[s]))'
    ',this._DL1=[],s++}'
)


def fills_read(shape: Fills, source: str) -> Record:
    raw = source.encode()
    return shape(parse(raw).root_node, raw)


def test_a_screens_fills_are_read_by_place_with_the_place_written_as_its_number() -> None:
    shape = Fills(anchor=Name("Up"), start="CustomLists.h.Up[$row][5]")
    assert fills_read(shape, FILLED) == {"dollar": {
        # One arm tests 2 or 3; the first of its two formattings is kept.
        "2": '""+(1e6>q._customBlock_Up("Cap",2,0)?q._customBlock_Comma(q._customBlock_Up("Cap",2,0)):"many")',
        "3": '""+(1e6>q._customBlock_Up("Cap",3,0)?q._customBlock_Comma(q._customBlock_Up("Cap",3,0)):"many")',
        # `s` is written as 4 where it stands whole, not inside `Spelunk`.
        "4": '""+a.engine.getGameAttribute("Spelunk")[4]',
    }}


def test_each_mark_is_its_own_first_fill() -> None:
    shape = Fills(anchor=Name("Up"), start="CustomLists.h.Up[$row][5]", marks=("}", "$"), record=lambda found: {key: {**row} for key, row in found.items()})
    assert table(fills_read(shape, FILLED))["4"] == {"}": '"x"', "$": '""+a.engine.getGameAttribute("Spelunk")[4]'}


def test_a_place_filled_twice_is_refused() -> None:
    twice = FILLED.replace("4==s&&", "3==s&&")
    with pytest.raises(FactNotFound, match="3 is filled twice"):
        fills_read(Fills(anchor=Name("Up"), start="CustomLists.h.Up[$row][5]"), twice)


def test_two_screens_filling_after_the_same_start_are_refused() -> None:
    # The same draw in a second function is a second screen: which one the
    # record is would be a guess.
    second = FILLED.replace("function draw()", "function other()")
    with pytest.raises(FactNotFound, match="2 blocks"):
        fills_read(Fills(anchor=Name("Up"), start="CustomLists.h.Up[$row][5]"), FILLED + second)


def test_a_start_that_matches_nothing_names_the_nearest_code() -> None:
    with pytest.raises(FactNotFound, match="nearest"):
        fills_read(Fills(anchor=Name("Up"), start="CustomLists.h.Up[$row][6]"), FILLED)


def test_a_sum_with_any_other_terms_matches_its_one_term_alone() -> None:
    # A later build adds a term to a sum (`... * 200 + JellyOperation(...)`);
    # `x + $$$` reads the earlier build's bare `x` and the later sum alike.
    shape = Pieces(pieces=("$base * (1 + $_ / 100) + $$$",), holes={"base": Int(1, 1000)})
    for code in ("function f(){return 200*(1+q/100)}", "function f(){return 200*(1+q/100)+j(41)}"):
        assert shape.values([canonical_of(parse(code.encode()).root_node)]) == {"base": 200}


def test_cases_reads_the_numbers_one_term_is_tested_against() -> None:
    shape = Pieces(pieces=("$tested ? $_ : $_",), holes={"tested": Cases()})
    code = "function f(){return 4==G[151]||18==G[151]||26==G[151]?1:2}"
    assert shape.values([canonical_of(parse(code.encode()).root_node)]) == {"tested": [4, 18, 26]}
    with pytest.raises(FactNotFound, match="more than one term"):
        shape.values([canonical_of(parse(code.replace("18==G", "18==H").encode()).root_node)])


def test_the_legend_talents_the_menagerie_names_are_read_with_their_unlock() -> None:
    from idleonwikibot.facts.world_7.legend_talents.legend_talent_names import (
        LEGEND_TALENT_NAMES,
    )

    code = (
        "function f(){if(0==g&&1==q._customBlock_MenagerieStuff(\"UnlockOwned\",14,0)&&"
        "(a.engine.getGameAttribute(\"CustomLists\").h.LegendTalents[40][0]=\"Minehead_My_Beloved\","
        "a.engine.getGameAttribute(\"CustomLists\").h.LegendTalents[41][0]=\"Two_Time_Jelly_Operation\"),0){}}"
    )
    records, refused = read(LEGEND_TALENT_NAMES, code)
    assert refused == {}
    assert records["legend_talent_names"] == {
        "unlock": 14, "names": {"40": "Minehead_My_Beloved", "41": "Two_Time_Jelly_Operation"}
    }
