"""Conditional chains, their tests and the ids they give, read as declared."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.canonical import Canon, canonical
from idleonwikibot.facts.shapes.composite import Entry, OneOf
from idleonwikibot.facts.shapes.gathered import Indexes
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType, Int, Number
from idleonwikibot.facts.shapes.ladder import AllOf, Family, Ladder, Pick


def _code(source: str) -> Canon:
    node = parse(source.encode()).root_node.named_children[0]
    return canonical(node.named_children[0] if node.type == "expression_statement" else node)


TEST = AllOf((("$below > R", {"below": Number()}), ("$stamp == 0", {"stamp": Indexes("StampLevel")})))
ITEMS = Family((Pick("random", "random.randomInt($low, $high)", {"low": Int(), "high": Int()}, "low", "high"),))


def test_a_test_reads_each_part_in_the_code_order() -> None:
    assert TEST.read(_code("0 == StampLevel[0][22] && .6 > R")) == {"stamp": [0.0, 22.0], "below": 0.6}


def test_a_part_of_another_kind_or_read_twice_refuses() -> None:
    with pytest.raises(HoleRefused):
        TEST.read(_code(".6 > R && 4 == i"))
    with pytest.raises(HoleRefused):
        TEST.read(_code(".6 > R && .7 > R"))


def test_a_family_spells_each_number_it_can_draw() -> None:
    assert ITEMS.read(_code('"Statue" + c.randomInt(1, 3)')) == {"items": ["Statue1", "Statue2", "Statue3"], "pick": "random"}
    assert Entry(ITEMS, "items").read(_code('"Gem"')) == ["Gem"]
    with pytest.raises(HoleRefused):
        ITEMS.read(_code('"Statue" + x'))


def test_a_chain_is_read_as_rows_closed_by_its_last_arm() -> None:
    chain = Ladder(TEST, ITEMS, closing=(("below", None),))
    assert chain.read(_code('.3 > R ? "A" : .6 > R ? "B" + c.randomInt(1, 2) : "C"')) == [
        {"below": 0.3, "items": ["A"]},
        {"below": 0.6, "items": ["B1", "B2"], "pick": "random"},
        {"below": None, "items": ["C"]},
    ]
    with pytest.raises(HoleRefused):
        chain.read(_code('"C"'))


def test_one_of_lays_spread_holes_in_its_declared_order() -> None:
    kinds: tuple[tuple[str, str, dict[str, HoleType]], ...] = (("gated", "$gate ? $then : $other", {"then": ITEMS, "gate": TEST, "other": Entry(ITEMS, "items")}),)
    read = OneOf(kinds, key=None, spread=("then", "gate")).read(_code('.5 > R ? "A" : "B"'))
    assert list(read.items()) == [("items", ["A"]), ("below", 0.5), ("other", ["B"])]
