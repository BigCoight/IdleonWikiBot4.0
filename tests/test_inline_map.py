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
        # letter instead of having the value substituted into it. It runs before
        # anything else the `return` reads, so it is its own statement ahead of
        # it (Task 11); the expectation was `return s = t.getX() ...`, a line
        # that read as a comparison chain.
        rendered = rewrite("return (s = t.getX()) + s;")
        assert rendered.startswith("s = t.getX()\nreturn ")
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
        # step twice. The peephole's own collapse refuses this too.
        rendered = rewrite("h = t[u++]; return h;")
        assert rendered == "h = t[u++]\nreturn h"

    def test_an_ordinary_value_is_still_inlined(self) -> None:
        assert rewrite("h = t.getX(); return h;") == "return t.getX()"


class TestAValueIsRefusedWhereItWouldStopBeingTrue:
    def test_a_bound_read_before_the_loop_is_not_inlined_into_it(self) -> None:
        # `ArbitraryCode.CardChanceDaily`. The game binds the array once, in the
        # loop's initialiser, and the body's first act rebinds `s`. Substituting
        # the bound makes the page index an item where the game indexes the map
        # from the second iteration on -- every token kept and the loop changed,
        # which is why no drop check can see it.
        rendered = rewrite("for (e = 0, s = t.h, u = s[i]; e < u.length;) { s = u[e]; ++e; }")
        assert "u = s[i]" in rendered
        assert "len(u)" in rendered
        assert "len(s[i])" not in rendered

    def test_a_value_used_in_the_same_pass_is_still_inlined(self) -> None:
        # The tempting wider rule -- refuse whenever the loop writes a base --
        # costs four rules a temporary that buys nothing, because the definition
        # and the use are one after the other and nothing between them touches
        # `s`. `o = o[str(...)] + 1` followed by `s[r] = o` is what that reads
        # like.
        rendered = rewrite("for (e = 0; e < 9; ++e) { s = t.h; u = s.y; q.z = u; }")
        assert "q.z = s.y" in rendered

    def test_a_value_read_before_its_assignment_is_not_inlined(self) -> None:
        # `createPolygon.MbsWireframe` walks `t` in one loop and sets
        # `t = getWidth(s)` in the initialiser of the next. Substituting put
        # the second loop's value into the first loop's bound -- a value
        # carried backwards in time, and every token still there.
        rendered = rewrite("for (e = 0; e < r;) { q.z = t[e]; ++e; } t = s.getX(); u = t;")
        assert "q.z = t[e]" in rendered
        assert "t = s.getX()" in rendered

    def test_a_use_above_the_assignment_inside_one_loop_is_still_inlined(self) -> None:
        # Inside a loop the order on the page is not the order in time: every
        # pass but the first reads what the pass before wrote.
        rendered = rewrite("for (e = 0; e < 9; ++e) { q.z = u; u = s.getX(); }")
        assert "q.z = s.getX()" in rendered

    def test_a_value_read_after_its_base_moves_is_not_inlined(self) -> None:
        # Definition and use are both in the body, but the body rebinds the base
        # between them, so the substitution is false by the time it is read.
        rendered = rewrite(
            "s = i.h; for (e = 0; e < 9; ++e) { u = s.y; s = t.h; q.z = u; }"
        )
        assert "u = s.y" in rendered
        assert "q.z = u" in rendered


class TestAnInlinedValueKeepsItsArithmetic:
    def test_a_value_with_a_top_level_operator_is_bracketed(self) -> None:
        # `Ninja.door`. `o = 1 + Ninja(…) / 100` dropped into `i * o * (…)`
        # read `i * 1 + Ninja(…) / 100 * (…)` -- every token kept and a
        # different sum. The value check could not run this rule at all until
        # Task A51, and found it the moment it could.
        rendered = rewrite("o = 1 + t.getX() / 100; return i * o * 2;")
        assert rendered == "return i * (1 + t.getX() / 100) * 2"

    def test_a_value_that_cannot_rebind_is_not_bracketed(self) -> None:
        assert rewrite("h = t.getX(); return h * 2;") == "return t.getX() * 2"
