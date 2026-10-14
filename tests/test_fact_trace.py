"""A fact shown on the code it reads: the spans a reader matched, and the page."""

from __future__ import annotations

from typing import Any

from pydantic import RootModel
from test_fact_shapes import FILLED, ROLL

from idleonwikibot.core.app import fact_code_view, server
from idleonwikibot.core.extract.facts import Fact, WholeFile
from idleonwikibot.core.extract.locate import find_definitions, parse
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.chain import Chain
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.facts.shapes.keyed import Keyed
from idleonwikibot.facts.shapes.trace import Trace, trace
from idleonwikibot.facts.world3.tiny_cog_roll import TINY_COG_ROLL


class Free(RootModel[Any]):
    """Any record."""


def traced(fact: Fact[Any], source: str) -> Trace:
    raw = source.encode()
    tree = parse(raw)
    return trace(fact, tree, raw, None if isinstance(fact.at, WholeFile) else find_definitions(tree))


def holes_of(found: Trace, source: str) -> dict[str, tuple[str, str]]:
    """Each hole mark as ``name -> (the code it spans, the value labelled)``."""
    raw = source.encode()
    held = {}
    for one in found.marks:
        if one.kind == "hole":
            name, _, value = one.label.partition(" = ")
            held[name] = (raw[one.start : one.end].decode(), value)
    return held


def test_the_tiny_cog_roll_marks_each_hole_with_its_value_on_the_code_it_read() -> None:
    found = traced(TINY_COG_ROLL, ROLL)
    assert found.how == "pieces" and found.refused is None
    assert holes_of(found, ROLL) == {
        "startCap": ("2", "2"),
        "gridBonus": ("69", "69"),
        "jellyBonus": ("29", "29"),
        "climbs": ("9", "9"),
        "climbChance": (".5", "0.5"),
        "lastKind": ("2", "2"),
        "tierCap": ("9", "9"),
    }
    assert [one.label for one in found.marks if one.kind == "piece"] == ["piece 1", "piece 2", "piece 3"]


def test_a_refused_piece_marks_its_nearest_candidate_and_the_pieces_that_matched() -> None:
    without = ROLL.replace('+q._customBlock_JellyOperation("RoG_BonusQTY",29,0)', "")
    found = traced(TINY_COG_ROLL, without)
    assert found.refused is not None and "holes not found: jellyBonus" in found.refused
    near = [one for one in found.marks if one.kind == "near"]
    assert len(near) == 1 and near[0].label.startswith("nearest candidate, ")
    assert "Grid_Bonus" in without.encode()[near[0].start : near[0].end].decode()
    assert found.body is not None


def test_a_threshold_chain_marks_each_threshold_with_the_value_below_it() -> None:
    code = 'function f(P){return 5>P?"A":15>P?"B":"C"}'
    fact = Fact(name="chain_x", about="x", at=WholeFile(), read=Chain(holds="A"), gives=Free)
    found = traced(fact, code)
    steps = {code[one.start : one.end]: one.label for one in found.marks if one.kind == "step"}
    assert steps == {"5": 'below 5 → "A"', "15": 'below 15 → "B"'}
    assert any(one.kind == "chain" and one.label.endswith('from 15 up: "C"') for one in found.marks)


def test_a_keyed_chain_marks_each_arm_with_its_keys() -> None:
    code = "function f(){return 1==k?10:2==k||3==k?20:30}"
    fact = Fact(name="keyed_x", about="x", at=WholeFile(), read=Keyed(holds=10.0), gives=Free)
    found = traced(fact, code)
    arms = {code[one.start : one.end]: one.label for one in found.marks if one.kind == "key"}
    assert arms == {"10": "1 → 10", "20": "2, 3 → 20", "30": "any other → 30"}


def test_a_fill_marks_the_arm_each_key_is_filled_in() -> None:
    fact = Fact(
        name="fills_x", about="x", at=WholeFile(), gives=Free,
        read=Fills(anchor=Name("Up"), start="CustomLists.h.Up[$row][5]"),
    )
    found = traced(fact, FILLED)
    assert [one.label.split(":")[0] for one in found.marks if one.kind == "arm"] == ["2", "3", "4"]


def test_a_hand_reader_is_shown_with_no_marks_and_its_file() -> None:
    fact = Fact(name="hand_x", about="x", at=WholeFile(), read=lambda node, source: {}, gives=Free)
    found = traced(fact, ROLL)
    assert found.how == "hand" and found.marks == () and found.body is None
    assert found.reader == "tests/test_fact_trace.py"


def test_the_page_draws_the_function_marked_and_names_each_value() -> None:
    raw = ROLL.encode()
    tree = parse(raw)
    context = {
        "name": "tiny_cog_roll", "error": None, "label": "1.22", "about": TINY_COG_ROLL.about,
        "builds": [{"label": "1.22", "state": "read"}],
        **fact_code_view.drawn(TINY_COG_ROLL, tree, raw, None),
    }
    page = server._html("fact_code.html", context=context).decode()
    assert "climbChance = 0.5" in page and "piece 3" in page
    assert context["undrawn"] == []
    # Every hole mark is a node of the drawn function, so the page can mark it.
    assert sum(1 for one in context["marks"] if one["kind"] == "hole") == 7


def test_a_published_repository_names_the_fact_it_is_read_from() -> None:
    from idleonwikibot.core.app import catalogue

    assert catalogue.entries()["TinyCogRollFacts"].fact == "tiny_cog_roll"
