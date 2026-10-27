"""Tests for the ported bonus formulas.

Expected values come from working the JavaScript branch of
``_customBlock_ArbitraryCode5Inputs`` by hand, not from running this module, so a
transcription mistake in the port shows up here.
"""

from __future__ import annotations

import pytest

from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.formula import (
    DEFAULT_SAMPLE_LEVELS,
    UnknownFormula,
    describe,
    evaluate,
    is_known,
)


class TestBranches:
    def test_add_with_no_second_coefficient_is_linear(self) -> None:
        # ArcadeShopInfo bonus 0: "+{ Base Damage", add, x1=1, x2=0
        assert evaluate("add", 1, 0, 50) == 50

    def test_add_with_second_coefficient_accelerates(self) -> None:
        # level*(x1+x2) + x2*level*(level-1)/2
        assert evaluate("add", 2, 1, 1) == pytest.approx(3)
        assert evaluate("add", 2, 1, 2) == pytest.approx(7)
        assert evaluate("add", 2, 1, 3) == pytest.approx(12)

    def test_decay_reaches_half_of_x1_at_level_x2(self) -> None:
        # ArcadeShopInfo bonus 2: "+{% Total Accuracy", decay, x1=60, x2=100
        assert evaluate("decay", 60, 100, 100) == pytest.approx(30)
        assert evaluate("decay", 60, 100, 0) == pytest.approx(0)

    def test_decay_approaches_x1(self) -> None:
        assert evaluate("decay", 60, 100, 10_000_000) == pytest.approx(60, rel=1e-3)

    def test_decay_multi_is_decay_plus_one(self) -> None:
        assert evaluate("decayMulti", 60, 100, 100) == pytest.approx(31)

    def test_big_base(self) -> None:
        assert evaluate("bigBase", 10, 3, 5) == 25

    def test_big_base_lower_is_the_per_level_step(self) -> None:
        assert evaluate("bigBaseLower", 10, 3, 5) == 3

    def test_interval_add(self) -> None:
        assert evaluate("intervalAdd", 1, 10, 25) == 3
        assert evaluate("intervalAdd", 1, 10, 9) == 1

    def test_interval_add_lower_is_one_on_the_step_level(self) -> None:
        assert evaluate("intervalAddLower", 1, 10, 9) == 1
        assert evaluate("intervalAddLower", 1, 10, 5) == 0

    def test_reduce(self) -> None:
        assert evaluate("reduce", 100, 2, 10) == 80

    def test_reduce_lower(self) -> None:
        assert evaluate("reduceLower", 100, 2, 10) == 78

    def test_add_lower(self) -> None:
        assert evaluate("addLower", 5, 2, 3) == 13

    def test_guild_bonus_is_add_minus_points_spent(self) -> None:
        expected = evaluate("add", 2, 1, 3) - 1 * 3
        assert evaluate("PtsSpentOnGuildBonus", 2, 1, 3) == pytest.approx(expected)

    def test_decay_lower_matches_the_difference_between_levels(self) -> None:
        step = evaluate("decay", 60, 100, 11) - evaluate("decay", 60, 100, 10)
        assert evaluate("decayLower", 60, 100, 10) == pytest.approx(step)


class TestDivisionByZero:
    """The game divides by (level + x2); guard rather than crash a whole run."""

    def test_decay_at_zero_denominator(self) -> None:
        assert evaluate("decay", 60, 0, 0) == 0

    def test_interval_add_with_zero_interval(self) -> None:
        assert evaluate("intervalAdd", 5, 0, 10) == 5


class TestUnknownFormulaFailsLoudly:
    def test_raises_rather_than_returning_zero(self) -> None:
        # The game returns 0 for an unrecognised name. Exporting a silent zero is
        # exactly the failure mode this rewrite exists to remove.
        with pytest.raises(UnknownFormula, match="notARealFormula"):
            evaluate("notARealFormula", 1, 2, 3)

    def test_is_known(self) -> None:
        assert is_known("decay")
        assert not is_known("notARealFormula")

    def test_describe_also_raises(self) -> None:
        with pytest.raises(UnknownFormula):
            describe("notARealFormula", 1, 2)


class TestDescriptions:
    @pytest.mark.parametrize(
        ("func", "x1", "x2", "expected"),
        [
            ("add", 1, 0, "1 per level"),
            ("decay", 60, 100, "approaches 60, half of it at level 100"),
            ("bigBase", 10, 3, "10 base, plus 3 per level"),
            ("intervalAdd", 1, 10, "1, plus 1 every 10 levels"),
            ("reduce", 100, 2, "100, reduced by 2 per level"),
        ],
    )
    def test_reads_like_prose(
        self, func: str, x1: float, x2: float, expected: str
    ) -> None:
        assert describe(func, x1, x2) == expected

    def test_coefficients_render_without_trailing_zeros(self) -> None:
        assert describe("bigBase", 10.0, 0.25) == "10 base, plus 0.25 per level"


class TestScaling:
    """What `formula.Bonus` used to answer, asked of the model that holds it.

    `Bonus` said in its own docstring that it "attaches to any model carrying
    func/x1/x2", which is what `Scaling` is -- except that a `Model` can be a
    field, be diffed, be presented and be exported, and a frozen dataclass held
    by nothing can do none of those. Nothing but this file ever imported it.
    """

    def test_fills_the_effect_slot(self) -> None:
        # The game marks the substitution point with "{".
        curve = Scaling(func="decay", x1=60, x2=100)
        assert curve.filled("+{% Total Accuracy", 100) == "+30% Total Accuracy"

    def test_only_the_first_slot_is_filled(self) -> None:
        curve = Scaling(func="add", x1=1, x2=0)
        assert curve.filled("+{ and { again", 5) == "+5 and { again"

    def test_description_delegates(self) -> None:
        curve = Scaling(func="decay", x1=60, x2=100)
        assert curve.description.startswith("approaches 60")

    def test_sample_uses_string_keys_for_json(self) -> None:
        sampled = Scaling(func="add", x1=1, x2=0).sample(DEFAULT_SAMPLE_LEVELS)
        assert sampled == {"1": 1, "10": 10, "25": 25, "50": 50, "100": 100}

    def test_an_empty_curve_answers_rather_than_raising_on_its_arguments(self) -> None:
        # The field is optional on every model that holds it, so a row the game
        # left blank arrives as a curve with no coefficients rather than as no
        # curve at all. `add(0, 0)` is 0 at every level, which is what the game
        # does with it.
        assert Scaling(func="add").at(10) == 0
