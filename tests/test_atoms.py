"""Tests read as atoms, code written with its parts named, and a name read at one index."""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.canonical import Canon, canonical
from idleonwikibot.facts.shapes.anchors import Indexed, occurrences
from idleonwikibot.facts.shapes.atoms import Alternatives, Atom, Atoms, Guards, negated
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import MemberOf
from idleonwikibot.facts.shapes.holes import HoleRefused, Int, Number, Text
from idleonwikibot.facts.shapes.inside import Every
from idleonwikibot.facts.shapes.written import Written

ATOMS = Atoms((
    Atom("this._N[$slot] > $value", {"slot": Int(), "value": Number()}, {"op": ">"}),
    Atom("Object.prototype.hasOwnProperty.call(this._M, $mark)", {"mark": Text()}, {"held": True}),
))


def parse_one(code: str) -> Canon:
    """The canonical tree of one expression."""
    return canonical(parse(code.encode()).root_node).children[0]


def read(reader: Any, code: str) -> Any:
    raw = code.encode()
    return reader(parse(raw).root_node, raw)


def test_each_guard_is_an_atom_outermost_first_a_negated_one_negated() -> None:
    reader = Collect("y = $_", {}, whole=("when", Guards(ATOMS)))
    code = 'if(this._N[3]>2&&q()){Object.prototype.hasOwnProperty.call(this._M,"Loan")||(y=1)}'
    # An `&&` guard's tests come innermost first, as every guard does.
    assert read(reader, code) == [{"when": [
        {"code": "q()"}, {"op": ">", "slot": 3, "value": 2.0}, {"held": False, "mark": "Loan"}]}]


def test_guards_stop_at_the_first_test_until_names() -> None:
    reader = Collect("y = $_", {}, whole=("when", Guards(ATOMS, until="this._N[$_] > $_")))
    assert read(reader, "if(q())if(this._N[3]>2)if(r())y=1") == [
        {"when": [{"op": ">", "slot": 3, "value": 2.0}, {"code": "r()"}]}]


def test_an_and_of_tests_is_all_and_a_negated_atom_is_not() -> None:
    reader = Collect("for (; $test; ) { $$$ }", {"test": Alternatives(ATOMS)})
    assert read(reader, "for(;this._N[1]>0&&r()||s();)t()") == [
        {"test": [[{"op": ">", "slot": 1, "value": 0.0}, {"code": "r()"}], [{"code": "s()"}]]}]
    assert negated({"mark": "Loan", "held": True}) == {"mark": "Loan", "held": False}
    assert negated({"op": ">", "slot": 1}) == {"not": [{"op": ">", "slot": 1}]}


def test_written_code_names_its_parts_and_drops_brackets_around_one_name() -> None:
    written = Written((
        ("this._N[$slot]", {"slot": Int()}, "slot{slot}"),
        ("$mark", {"mark": MemberOf(None, owner=("this._N[$_].h",))}, "{mark}"),
    ))
    reader = Collect("x = $value", {"value": written})
    code = "x=Math.ceil(c.asNumber(this._N[3])+.3*(this._N[1].h.Loan))"
    assert read(reader, code) == [{"value": "Math.ceil(slot3+.3*Loan)"}]


def test_a_member_of_no_owner_named_refuses() -> None:
    mark = MemberOf(None, owner=("this._N[$_].h",))
    # Set into a member: a local set to a member chain is an alias, gone from the tree.
    reader = Collect("o.x = $value", {"value": mark})
    assert read(reader, "o.x=this._N[2].h.Loan;o.x=q.h.Other") == [{"value": "Loan"}]
    with pytest.raises(HoleRefused, match="none of"):
        mark.read(parse_one("q.h.Other"))


def test_an_indexed_name_is_read_at_that_index_only() -> None:
    raw = b"a=CL.HolesInfo[62][1];b=CL.HolesInfo[32][1];c=x.HolesInfo"
    found = occurrences(parse(raw).root_node, raw, Indexed("HolesInfo", "62"))
    assert [one.start_byte for one in found] == [5]


def test_every_reads_the_whole_match_as_one_more_hole() -> None:
    reader = Collect("g($rows)", {"rows": Every("y = $value", {"value": Int()}, whole=("when", Guards(ATOMS)))})
    assert read(reader, "g(function(){if(this._N[0]>1){y=4}y=5})") == [{"rows": [
        {"value": 4, "when": [{"op": ">", "slot": 0, "value": 1.0}]}, {"value": 5, "when": []}]}]
