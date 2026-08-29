"""Tests for the rewriter's inline map: whose it is, and where it may be used.

The map records temporaries whose value has been substituted at every use. Three
things went wrong with it at once, and each is a statement here:

* it was cleared by the assignment that filled it, so `_collect_inlinable` saw
  the *previous* rule's map and spliced one rule's temporaries into the next;
* a value was substituted into an assignment's **target**, which is a place and
  not a value, giving `me.getWidth(s) = me.getWidth(s)`;
* a value carrying `++` was inlined, so a counter stepped twice.
"""

from __future__ import annotations

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.locate import find_definitions, parse
from idleonwikibot.core.logic.rewrite import Rewriter


def rewrite(body: str, function: str = "_customBlock_Demo") -> str:
    raw = f"r._customBlock_Demo = function (e, t, i) {{{body}}}".encode()
    tree = parse(raw)
    return Rewriter(raw).rewrite(_body(tree, function)).text


def _body(tree: Tree, function: str) -> Node:
    for definition in find_definitions(tree):
        if definition.name == function:
            return definition.body
    raise AssertionError(f"no definition named {function}")


class TestTheMapBelongsToOneRule:
    def test_a_rule_renders_the_same_however_many_came_before_it(self) -> None:
        # `_inlined` used to be cleared by the assignment that filled it, so
        # `_collect_inlinable` rendered this rule's values through the last
        # rule's map. Measured on 1.20a: 19 of the 57 logic functions changed
        # what a later rule said, and it compounded.
        raw = b"""
            r._customBlock_Demo = function (e, t, i) { s = t.getX(); return s; };
            r._customBlock_Other = function (e, t, i) { s = t.getY(); return s; };
        """
        tree = parse(raw)
        rewriter = Rewriter(raw)
        alone = rewriter.rewrite(_body(tree, "_customBlock_Demo")).text
        rewriter.rewrite(_body(tree, "_customBlock_Other"))
        assert rewriter.rewrite(_body(tree, "_customBlock_Demo")).text == alone

    def test_the_map_does_not_survive_into_the_next_rewrite(self) -> None:
        raw = b"r._customBlock_Demo = function (e, t, i) { qq = t.getX(); return qq; };"
        tree = parse(raw)
        rewriter = Rewriter(raw)
        rewriter.rewrite(_body(tree, "_customBlock_Demo"))
        assert "qq" in rewriter._inlined
        rewriter.rewrite(parse(b"zz = 1;").root_node)
        assert "qq" not in rewriter._inlined


class TestAValueNeverGoesIntoATarget:
    def test_an_inlined_name_keeps_its_letter_on_the_left(self) -> None:
        # In expression position the assignment is not dead -- its value is what
        # the expression evaluates to -- so it stays, and the target keeps its
        # letter instead of having the value substituted into it.
        rendered = rewrite("return (s = t.getX()) + s;")
        assert rendered.startswith("return s = t.getX()")
        assert "t.getX() = " not in rendered

    def test_a_dead_assignment_goes_in_statement_position(self) -> None:
        # Its value has been substituted at every use, so the line writes a name
        # nothing reads. The same rule `_declarations` already applies to `var`.
        assert rewrite("s = t.getX(); return s;") == "return t.getX()"

    def test_a_member_target_is_never_dropped(self) -> None:
        # Only a bare name can be dead. `x.y = …` writes something real.
        assert rewrite("t.y = 1; return 2;") == "t.y = 1\nreturn 2"


class TestACounterIsEvaluatedOnce:
    def test_a_value_that_steps_a_counter_is_not_inlined(self) -> None:
        # `h = t[u++]` then a use of `h`: substituting would step `u` at the use
        # instead, and where two temporaries chain onto one increment it would
        # step twice. The peephole's own collapse has refused this since Task 06.
        rendered = rewrite("h = t[u++]; return h;")
        assert rendered == "h = t[u++]\nreturn h"

    def test_an_ordinary_value_is_still_inlined(self) -> None:
        assert rewrite("h = t.getX(); return h;") == "return t.getX()"
