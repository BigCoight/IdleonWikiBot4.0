"""Tests for lifting a C-style ``for``'s initialisers above the loop.

``for (init; cond; step) body`` is ``init; while (cond) { body; step }`` -- the
initialiser runs exactly once, before the first test -- so hoisting it is
meaning-preserving whatever it holds. The tests that matter most say what does
*not* move: the increment clause runs per iteration, and an assignment welded
into the *condition* runs per iteration too.

The specimen, ``Breeding.ShinyBonusS``, is pinned at the bottom against the real
bundle.
"""

from __future__ import annotations

import pytest
from tree_sitter import Node, Tree

from idleonwikibot.core.extract.locate import find_definitions, parse
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.logic.rewrite import Rewriter


def rewrite(body: str) -> str:
    """Rewrite ``function (e, t, i) { <body> }``, with the inliner switched off.

    These are statements about the *header*. In a fixture this small every
    temporary is written exactly once, so the inliner substitutes it away and
    ``t = e++`` comes back as ``e++ = e++`` -- which says nothing about the
    hoist and would make each of these read as a test of `_collect_inlinable`.
    The specimen at the bottom runs the whole pipeline.
    """
    raw = f"r._customBlock_Demo = function (e, t, i) {{{body}}}".encode()
    tree = parse(raw)
    return Rewriter(raw, inline=False).rewrite(_body(tree)).text


def _body(tree: Tree) -> Node:
    for definition in find_definitions(tree):
        if definition.name == "_customBlock_Demo":
            return definition.body
    raise AssertionError("no definition parsed")


class TestWhatMovesAboveTheLoop:
    def test_a_single_initialiser_is_hoisted(self) -> None:
        assert rewrite("for (e = 0; 4 > e;) t = e++;") == (
            "e = 0\nfor (e < 4):\n    t = e++"
        )

    def test_every_initialiser_of_a_comma_list_is_hoisted_in_order(self) -> None:
        # 179 of the bundle's 280 `for` statements carry one of these. Flattened
        # into the header they produced a `for (` running to three lines, whose
        # condition was not on the first of them.
        assert rewrite("for (t = 1, i = 2, e = 0; 4 > e;) s = e++;") == (
            "t = 1\ni = 2\ne = 0\nfor (e < 4):\n    s = e++"
        )

    def test_a_declaration_initialiser_is_hoisted_too(self) -> None:
        assert rewrite("for (var e = 0; 4 > e;) t = e++;") == (
            "e = 0\nfor (e < 4):\n    t = e++"
        )

    def test_a_loop_with_no_initialiser_is_unchanged(self) -> None:
        assert rewrite("for (; 4 > e;) t = e++;") == "for (e < 4):\n    t = e++"


class TestWhatStaysInTheHeader:
    def test_the_increment_clause_stays(self) -> None:
        # It runs once per iteration. Hoisting it would be the change of meaning
        # this is careful not to make. Measured: none of the bundle's 280 `for`
        # statements carries one -- the compiler folds the step into the body --
        # so nothing in the corpus exercises this and it is pinned here instead.
        assert rewrite("for (e = 0; 4 > e; e++) t = e;") == (
            "e = 0\nfor (e < 4; e++):\n    t = e"
        )

    def test_an_assignment_inside_the_condition_stays(self) -> None:
        # `e < 10 && (t = e++, cond)` assigns on every pass. Eleven rules in the
        # corpus are this shape and all eleven are left as they are and counted,
        # which is the whole of what "leave it and count it" means here.
        rendered = rewrite("for (e = 0; 10 > e && (t = e++, 0 < t);) s = t;")
        assert rendered.startswith("e = 0\nfor (e < 10 and (t = e++")


class TestTheSpecimen:
    @pytest.mark.slow
    def test_shiny_bonus_reads_as_ordinary_nested_loops(
        self, real_decipherer: Decipherer | None
    ) -> None:
        if real_decipherer is None:
            pytest.skip("the game is not installed")
        body = real_decipherer.decipher("Breeding", "ShinyBonusS").formula
        # Two `for (` headers, three initialisers and a `new l()` before this.
        assert "for index in range(4):" in body
        # `r.ShinyBonusS = new StringMap()`, not `cache.DNSM.ShinyBonusS`. `r`
        # aliases two different paths in this rule -- `cache.DNSM` and
        # `cache.DNSM.ShinyBonusS` -- so substituting either everywhere would be
        # wrong in the other place, and the de-aliaser leaves it alone. That
        # caution is what stopped twelve rules losing a whole branch; the cost
        # is 77 rules that still show a one-letter alias, and recovering those
        # wants a scope *and order* analysis rather than this one.
        assert "ShinyBonusS = new StringMap()" in body
        # The inner loop keeps the compiler's letter. Its body writes the
        # counter four lines in -- the game reuses `o` to hold a bonus it is
        # about to store -- and `index2` there would be a promise about what
        # the name holds that the rule itself breaks.
        assert "for o in range(len(CustomLists.PetStats[" in body
        # And nothing left spelling a loop the old way.
        assert "for (" not in body
        assert "++" not in body


class TestACommaListUsedAsAValue:
    """The comma operator means one thing in each position, and the renderer
    now asks for the one it means.

    In statement position `a, b` is two statements, and that is what lets a
    short-circuit buried in a comma list become an `if`. In a **value** -- a
    condition, an operand -- it is one value, being the last element, with the
    ones before it evaluated for their effects. The handler rendered the
    statement reading everywhere, so a comma list inside a condition put a
    newline inside that condition's own brackets:

        for (i < round(SushiStuff("MaxTier", 0, 0) + 1) and (n = i++
        save.Sushi[5][n] >= 0)):

    Neither line's brackets balance, so neither is anything a reader can follow
    -- and the peephole parses this text back by indentation, so neither is
    anything a later pass can read either. 17 rules were cut in half this way.
    """

    def test_a_comma_list_in_a_condition_stays_on_one_line(self) -> None:
        rendered = rewrite("for (i = 0; i < 4 && (n = i++, save.X[n] > 0);) s = n;")
        assert "(n = i++, save.X[n] > 0)" in rendered

    def test_the_initialiser_is_still_one_statement_to_a_line(self) -> None:
        # The other position, and the one caller that used to reach the value
        # handler from statement position. Each initialiser runs once, before
        # the loop, so each gets its own line -- and the range idiom looks for
        # `i = 0` on a line of its own.
        rendered = rewrite("for (i = 0, save.X = 1; i < 4;) s = i;")
        assert rendered.startswith("i = 0\nsave.X = 1\nfor (")

    def test_no_rendered_line_splits_a_bracket(self) -> None:
        # The invariant the split broke, stated directly.
        rendered = rewrite("for (i = 0; i < 4 && (n = i++, save.X[n] > 0);) s = n;")
        for line in rendered.split("\n"):
            assert _balanced(line), line


def _balanced(line: str) -> bool:
    """Whether one line closes every bracket it opens, strings skipped."""
    depth, quoted = 0, False
    for character in line:
        if character == '"':
            quoted = not quoted
        elif quoted:
            continue
        elif character in "([":
            depth += 1
        elif character in ")]":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0
