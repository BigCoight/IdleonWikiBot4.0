"""Tests for printing the names somebody worked out for a rule's inputs.

The applier half of what `tools/logic_inputs.py` proposes. What matters most is
what it *refuses*: a name is per-rule, only a confirmed one prints by default,
and a letter the rule reuses for a temporary gets no name at all.
"""

from __future__ import annotations

import pytest
from tree_sitter import Node

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.inputs import assigned_names, names_for
from idleonwikibot.core.logic.rewrite import Rewriter
from idleonwikibot.repos.overrides import LogicInput, logic_inputs


def body(source: str) -> tuple[Node, bytes]:
    """The statement block of ``function (e, t, i) { ... }``, and its bytes."""
    raw = f"x = function (e, t, i) {{{source}}}".encode()
    tree = parse(raw)
    stack = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "statement_block":
            return node, raw
        stack.extend(node.children)
    raise AssertionError("no function body parsed")


def entry(name: str = "ninja", verdict: str = "proposed", param: str = "t") -> dict:  # type: ignore[type-arg]
    return {
        ("Fn.Rule", param): LogicInput(
            rule="Fn.Rule", input=param, name=name, verdict=verdict, evidence="indexes save.Ninja"
        )
    }


class TestWhichNamesAreShown:
    def test_a_confirmed_name_is_printed_unmarked(self) -> None:
        node, _ = body("return t;")
        found = names_for("Fn.Rule", ("t", "i"), node, False, entry(verdict="confirmed"))
        assert found.shown == {"t": "ninja"}
        assert (found.confirmed, found.proposed) == (1, 0)

    def test_a_proposal_is_absent_until_it_is_asked_for(self) -> None:
        # The property Task 25 established for save slots and this inherits:
        # default output is what it was before any of this existed.
        node, _ = body("return t;")
        assert names_for("Fn.Rule", ("t",), node, False, entry()).shown == {}

    def test_a_proposal_asked_for_is_marked(self) -> None:
        node, _ = body("return t;")
        found = names_for("Fn.Rule", ("t",), node, True, entry())
        assert found.shown == {"t": "?ninja"}
        assert (found.confirmed, found.proposed) == (0, 1)

    def test_a_name_belongs_to_one_rule(self) -> None:
        # `t` is the atom in `AtomCollider.AtomBonuses` and something else in
        # the next branch. A rule the entry does not name gets nothing.
        node, _ = body("return t;")
        assert names_for("Fn.Other", ("t",), node, True, entry()).shown == {}


class TestTheShadowingRefusal:
    def test_a_letter_the_rule_reassigns_gets_no_name(self) -> None:
        # `for (t = e++, ...)` -- the compiler reuses its letters, so here `t`
        # is the parameter until the loop and a counter afterwards. One name on
        # two values is decision 22's failure with the maintainer's own word on it.
        node, _ = body("t = 0; return t;")
        found = names_for("Fn.Rule", ("t",), node, True, entry())
        assert found.shown == {}
        assert found.shadowed == ("t",)

    def test_an_increment_counts_as_a_write(self) -> None:
        node, _ = body("return t++;")
        assert names_for("Fn.Rule", ("t",), node, True, entry()).shadowed == ("t",)

    def test_a_declaration_counts_as_a_write(self) -> None:
        node, _ = body("var t = 4; return t;")
        assert names_for("Fn.Rule", ("t",), node, True, entry()).shadowed == ("t",)

    def test_reading_the_letter_is_not_writing_it(self) -> None:
        node, _ = body("return t + s[t];")
        assert names_for("Fn.Rule", ("t",), node, True, entry()).shown == {"t": "?ninja"}

    @pytest.mark.parametrize(
        "source,expected",
        [("a = 1;", {"a"}), ("a += 1;", {"a"}), ("var b = 2;", {"b"}), ("c--;", {"c"}), ("return d;", set())],
    )
    def test_every_shape_of_write_is_seen(self, source: str, expected: set[str]) -> None:
        node, _ = body(source)
        assert assigned_names(node) >= expected


class TestTheRenameReachesTheText:
    def test_the_input_is_renamed_wherever_it_is_an_identifier(self) -> None:
        node, source = body("return t + x.t + save[\"t\"];")
        rewritten = Rewriter(source).rewrite(node, {"t": "?ninja"})
        # Only the identifier moves. A property called `t` and the string "t"
        # are different things, which is why this runs on the tree and not over
        # the rendered text.
        assert rewritten.text == 'return ?ninja + x.t + save["t"]'

    def test_an_unnamed_input_keeps_its_letter(self) -> None:
        node, source = body("return t + i;")
        assert Rewriter(source).rewrite(node, {"t": "ninja"}).text == "return ninja + i"


class TestTheRecordedFile:
    def test_nothing_is_confirmed_yet_so_no_formula_changes(self) -> None:
        # The same guard `tests/test_save_slots.py` puts on the save-slot atlas:
        # a later bulk promotion has to change a test on purpose, because it
        # moves the logic-diff baseline for every rule it touches.
        assert logic_inputs(), "the transcribed round should not be empty"
        assert [e for e in logic_inputs().values() if e.is_confirmed] == []

    def test_every_entry_carries_its_evidence(self) -> None:
        for recorded in logic_inputs().values():
            assert recorded.evidence.strip(), f"{recorded.rule} {recorded.input}"
