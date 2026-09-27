"""Tests for the check that reads a rendering which keeps every token and moves.

Two questions, and the second half of each is what makes it usable: a loop bound
the page moves is only a defect where the *game's* loop does not move it, and a
counter is not a moving bound. Without either half the check reports every loop
in the corpus and is worth nothing.
"""

from __future__ import annotations

from idleonwikibot.core.extract.locate import find_definitions, parse
from idleonwikibot.core.tools.checks.distortion import (
    bundle_moves,
    page_moves,
    self_assignments,
)


def _body(raw: bytes, function: str = "_customBlock_Demo"):  # type: ignore[no-untyped-def]
    for definition in find_definitions(parse(raw)):
        if definition.name == function:
            return definition.body
    raise AssertionError(f"no definition named {function}")


class TestALoopBoundTheBodyMoves:
    def test_a_bound_reading_a_name_the_body_rebinds_is_found(self) -> None:
        # `ArbitraryCode.CardChanceDaily` as it read before Task A51: the page
        # indexes an item from the second iteration where the game indexes the
        # map, and every token is still there, so no drop check can see it.
        formula = (
            "while e < len(s[save.AFKtarget]):\n"
            "    s = s[save.AFKtarget][e]\n"
            "    e += 1"
        )
        assert page_moves(formula) == [
            ("while e < len(s[save.AFKtarget]):", "s")
        ]

    def test_a_counter_is_not_a_moving_bound(self) -> None:
        # `e` is in the condition and written every pass. That is what a loop
        # variable is for; reading it as the bound moving reports every loop in
        # the corpus and the check stops meaning anything.
        formula = "while e < len(t):\n    s = t[e]\n    e += 1"
        assert page_moves(formula) == []

    def test_a_counter_written_the_long_way_is_still_a_counter(self) -> None:
        formula = "while e < len(t):\n    e = e + 1"
        assert page_moves(formula) == []

    def test_the_range_idiom_is_asked_the_same_question(self) -> None:
        formula = "for index in range(len(t)):\n    t = t[index]"
        assert page_moves(formula) == [("for index in range(len(t)):", "t")]


class TestTheGamesOwnLoopIsAskedToo:
    def test_a_bound_the_game_moves_itself_is_not_a_finding(self) -> None:
        # `Ninja.GenerateItem`. The game really does rebind both the counter and
        # the bound inside the loop, so the page repeating that is faithful.
        # Asking only the page would report it, which is the reason this check
        # reads the bundle at all.
        raw = (
            b"r._customBlock_Demo = function (e, t, i) {"
            b"for (o = 0, u = 9; o < u;) { o = 1; u = 2; } return 1; };"
        )
        assert bundle_moves(_body(raw), raw) == {"o", "u"}

    def test_a_bound_the_game_binds_once_moves_nothing(self) -> None:
        raw = (
            b"r._customBlock_Demo = function (e, t, i) {"
            b"for (e = 0, t = s.h[i]; e < t.length;) { s = t[e]; ++e; } return 1; };"
        )
        assert bundle_moves(_body(raw), raw) == set()


class TestANameAssignedToItself:
    def test_a_self_assignment_in_a_condition_is_found(self) -> None:
        formula = "if null != save.AFKtarget and s = M, save.AFKtarget = save.AFKtarget:"
        assert self_assignments(formula) == [
            (formula, "save.AFKtarget")
        ]

    def test_a_comparison_is_not_an_assignment(self) -> None:
        assert self_assignments("if save.X == save.X:") == []

    def test_an_ordinary_assignment_is_not_one(self) -> None:
        assert self_assignments("save.X = save.Y") == []
