"""Checking a rule against the game's own recorded answer.

The parsing and judging are unit-tested on literals here; the run against the
real corpus is a tool, not a test, because it needs the installed bundle and a
save and takes a minute.
"""

from __future__ import annotations

import math

import pytest

from idleonwikibot.core.tools.checks.absurdity import _arguments, judge
from idleonwikibot.core.tools.checks.oracle import _literal, _parse, _split, compare
from idleonwikibot.core.tools.checks.value_eval import Undecidable, _number


def test_a_recorded_call_is_read_as_a_function_a_branch_and_its_arguments() -> None:
    assert _parse('idleon.callFunction("ArcaneType", "ArcaneUpgBonus", 45, 0)') == (
        "ArcaneType",
        ("ArcaneUpgBonus", 45.0, 0.0),
    )


def test_anything_that_is_not_a_call_is_not_half_read() -> None:
    # 78 of the 431 recorded values are raw attribute reads or hand-written
    # JavaScript. Counted, never guessed at.
    assert _parse('idleon.getAttr("Tasks")[2][4][6]') is None
    assert _parse("(() => { return 1; })()") is None


def test_arguments_split_at_the_top_level_only() -> None:
    assert _split('"F", g(1, 2), 3') == ['"F"', "g(1, 2)", "3"]
    assert _split('"a,b", 1') == ['"a,b"', "1"]


def test_a_shipped_number_spelled_as_text_is_a_number_to_arithmetic() -> None:
    # The game spells most of its own numbers as strings and reads them back
    # through `asNumber`, which the bundle converter strips as a wrapper. The
    # coercion belongs in the arithmetic and not in the read: coercing at the
    # read turned `"1"` into 1.0 before a comparison, and `Holes.BuildCost` took
    # the wrong branch and returned 50 where the game returned 6.
    assert _number("300000") == 300000.0
    with pytest.raises(Undecidable):
        _number("Bravery")


def test_two_answers_are_the_same_within_float_drift() -> None:
    assert compare(6, 6.0)
    assert compare(1 / 3, 0.3333333333333)
    assert not compare(50, 70.0)


def test_a_zero_is_never_called_absurd() -> None:
    # One account. A rule reading a feature nobody here has reached answers 0
    # for a reason that says nothing at all about the rule.
    assert judge(0.0) == ""
    assert judge(1e12) == ""


def test_nan_and_infinity_are_absurd_however_they_arose() -> None:
    assert judge(math.nan) == "not a number"
    assert judge(math.inf) == "infinite"
    assert "magnitude" in judge(1e80)


def test_one_parameter_is_varied_at_a_time() -> None:
    # Every combination of three values over four parameters is 81 runs, and
    # the extra 78 find nothing a person would read.
    assert _arguments(0) == [()]
    assert _arguments(2) == [
        (0.0, 0.0),
        (1.0, 0.0),
        (2.0, 0.0),
        (0.0, 1.0),
        (0.0, 2.0),
    ]


def test_a_literal_keeps_its_kind() -> None:
    assert _literal('"ArcaneUpgBonus"') == "ArcaneUpgBonus"
    assert _literal("45") == 45.0
