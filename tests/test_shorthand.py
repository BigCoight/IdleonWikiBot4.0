"""Tests for writing a statement the short way once its meaning is settled.

Every one of these three transforms is provable, and every one has a trap that a
looser version walks into. The traps are what most of this file is: an augmented
assignment that is wrong reads exactly as convincingly as one that is right, so
the cases the pass must *decline* matter more than the ones it takes.
"""

from __future__ import annotations

from idleonwikibot.core.logic.blocks import _parse, _render
from idleonwikibot.core.logic.shorthand import shorten


def short(text: str) -> str:
    """One rule's text through the shorthand passes alone."""
    statements, _ = _parse(text.split("\n"), 0, 0)
    return "\n".join(_render(shorten(statements)))


class TestAugmentedAssignment:
    def test_a_bracketed_accumulation_is_augmented(self) -> None:
        assert short("save.X = (save.X + 1)") == "save.X += 1"

    def test_a_bare_accumulation_is_augmented(self) -> None:
        assert short("save.X = save.X + 1") == "save.X += 1"

    def test_every_operator_is_covered(self) -> None:
        assert short("a = a - 1") == "a -= 1"
        assert short("a = a * 2") == "a *= 2"
        assert short("a = a / 2") == "a /= 2"

    def test_a_subscripted_target_is_augmented_when_it_matches_exactly(self) -> None:
        assert short("save.X[floor(t)] = save.X[floor(t)] + 1") == "save.X[floor(t)] += 1"

    def test_a_different_index_is_not_the_same_target(self) -> None:
        # `a[i] = a[i + 1] + 1` reads shorter as `a[i] += 1` and means something
        # else entirely. The left side must equal the leading term as text.
        assert short("a[i] = a[i + 1] + 1") == "a[i] = a[i + 1] + 1"

    def test_a_name_that_merely_starts_the_same_is_not_the_target(self) -> None:
        # Real, from the corpus: `ResearchExpIndi` and `ResearchExpIndi2`. A
        # prefix match calls this an augmentation and drops the `2`.
        text = "cache.DNSM.ResearchExpIndi = cache.DNSM.ResearchExpIndi2 * 4"
        assert short(text) == text

    def test_a_subscript_read_of_the_target_is_not_the_target(self) -> None:
        # Also real: `r = r[("" + x)] + 1`. `r` and `r[…]` are not the same thing.
        assert short('r = r[("" + x)] + 1') == 'r = r[("" + x)] + 1'

    def test_precedence_decides_where_the_leading_term_ends(self) -> None:
        # The top level of `X * 2 + 1` is the `+`, so the leading term is `X * 2`,
        # not `X`. Splitting at the `*` would write `X *= 2 + 1`, which multiplies
        # by three where the game adds one.
        assert short("X = X * 2 + 1") == "X = X * 2 + 1"

    def test_subtraction_does_not_commute(self) -> None:
        # `X = a - X` is not `X -= a`: it is `a - X`, the other way round.
        assert short("X = a - X") == "X = a - X"

    def test_repeated_subtraction_is_declined(self) -> None:
        # `X - a - b` is `X - (a + b)`. `X -= a - b` is `X - (a - b)`, which is
        # `X - a + b`. Neither shape occurs in 1.19, which is why this is pinned
        # here rather than left to the corpus to catch.
        assert short("X = X - a - b") == "X = X - a - b"
        assert short("X = X / a / b") == "X = X / a / b"

    def test_a_single_subtraction_or_division_is_fine(self) -> None:
        assert short("X = X - a") == "X -= a"
        assert short("X = X / a") == "X /= a"

    def test_addition_absorbs_a_following_subtraction(self) -> None:
        # `X + a - b` is `X + (a - b)`, so leading with `+` re-associates safely
        # however the rest of the chain runs.
        assert short("X = X + a - b") == "X += a - b"


class TestRedundantBrackets:
    def test_a_bracket_wrapping_the_whole_right_hand_side_goes(self) -> None:
        assert short("x = (a * b)") == "x = a * b"

    def test_a_bracket_that_closes_in_the_middle_stays(self) -> None:
        # `(a) + (b)`: the opening bracket's match is not the final character, so
        # removing it would not even be well formed.
        assert short("x = (a) + (b)") == "x = (a) + (b)"

    def test_an_inner_bracket_is_left_alone(self) -> None:
        # Decision 60: nothing here reasons about precedence. `(a + b) * c` and
        # `a + b * c` are different sums.
        assert short("x = ((a + b) * c)") == "x = (a + b) * c"

    def test_a_bracket_inside_a_string_does_not_confuse_the_walk(self) -> None:
        assert short('x = ("a(b" + c)') == 'x = "a(b" + c'


class TestElif:
    def test_an_else_holding_a_lone_if_becomes_elif(self) -> None:
        text = "if a:\n    x = 1\nelse:\n    if b:\n        x = 2"
        assert short(text) == "if a:\n    x = 1\nelif b:\n    x = 2"

    def test_an_else_holding_an_if_with_its_own_else_becomes_elif(self) -> None:
        # In the source that else body holds exactly one statement -- the `if`,
        # whose `else` is part of it. Rendered by indentation the inner `else:`
        # reads as a second statement, which is why a survey of the text counted
        # 22 of these when there are 37.
        text = "if a:\n    x = 1\nelse:\n    if b:\n        x = 2\n    else:\n        x = 3"
        assert short(text) == "if a:\n    x = 1\nelif b:\n    x = 2\nelse:\n    x = 3"

    def test_nesting_is_flattened_all_the_way_down(self) -> None:
        # `RevProwCalc` nests six deep and comes out as one flat chain.
        text = (
            "if a:\n    x = 1\nelse:\n    if b:\n        x = 2\n    else:\n"
            "        if c:\n            x = 3"
        )
        assert short(text) == "if a:\n    x = 1\nelif b:\n    x = 2\nelif c:\n    x = 3"

    def test_an_else_with_more_than_the_if_is_left_alone(self) -> None:
        text = "if a:\n    x = 1\nelse:\n    y = 0\n    if b:\n        x = 2"
        assert short(text) == text

    def test_an_else_holding_a_loop_is_left_alone(self) -> None:
        text = "if a:\n    x = 1\nelse:\n    for s in range(3):\n        x = 2"
        assert short(text) == text


class TestUntouched:
    def test_a_statement_with_nothing_to_shorten_comes_back_identical(self) -> None:
        text = "if save.X > 0:\n    return Talent(1, 26) / 100\nreturn 0"
        assert short(text) == text

    def test_a_chained_assignment_is_not_treated_as_one_assignment(self) -> None:
        # `simplify` splits these before the shorthand runs; if one ever arrives
        # here it must be left alone rather than half-read.
        assert short("a = b = 0") == "a = b = 0"


class TestABracketRoundAWholeCondition:
    """Decision 60's rule, reaching the header it had never been applied to.

    This pass only ever rewrote assignments, so a condition kept whatever the
    branch it came from happened to give it. A real `if` arrived without a
    bracket and a ternary arrived with one, and `WeeklyBoss.TaskQTY` asked the
    same question 26 times with the first 17 bracketed and the rest not. 172
    headers in the corpus were the bracketed spelling; none are now.
    """

    def test_a_bracket_wrapping_the_whole_condition_goes(self) -> None:
        assert short("if (a == 1):\n    b = 2") == "if a == 1:\n    b = 2"

    def test_elif_and_while_are_the_same_case(self) -> None:
        assert short("while (a < 2):\n    b = 2") == "while a < 2:\n    b = 2"

    def test_a_bracket_round_only_part_of_it_stays(self) -> None:
        # `(a) and (b)` is two brackets, neither wrapping the whole condition.
        # Nothing here reasons about precedence, so both are left.
        text = "if (a) and (b):\n    c = 2"
        assert short(text) == text

    def test_an_inner_bracket_that_reaches_the_end_is_not_the_whole(self) -> None:
        # `a and (b)` ends in `)` but does not start the bracket that closes
        # there. Matching on the last character alone would eat the `a`.
        text = "if a and (b):\n    c = 2"
        assert short(text) == text

    def test_a_loop_header_is_not_a_condition(self) -> None:
        # `range(4)` ends in a bracket that does not wrap a condition, because
        # there is no condition. Matching `for` here would eat the range.
        text = "for index in range(4):\n    save.X[index] = 1"
        assert short(text) == text
