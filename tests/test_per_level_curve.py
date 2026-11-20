"""The per-level curve a data page publishes, and the notation written from it.

`Module:PerLevel` writes the same notation from the same fields; these cases are
the ones checked against it on the wiki, so a change here that is not made there
draws one table one way and the next another.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.wiki.curves import (
    PerLevel,
    curve,
    curve_text,
    notation_figure,
    per_level,
)

CASES = [
    (curve("add", per=20), "value", "{20 per level}"),
    (curve("add", per=2.5, base=25), "value", "{25 + 2.5 per level}"),
    (curve("decay", x1=40, x2=70), "value", "{40 × level ÷ (70 + level)}"),
    (curve("decayMulti", x1=2.4, x2=70), "value", "{1 + 2.4 × level ÷ (70 + level)}"),
    (curve("add", per=10 * (1 + 19 / 30)), "multi", "{1 + 0.1633 per level}"),
    (curve("add", per=2 * 31 / 30), "value", "{2.067 per level}"),
    (curve("double", per=3, every=50), "value", "{3 × level × 2^floor(level ÷ 50)}"),
    (curve("ceil", every=4), "value", "{ceil(level ÷ 4)}"),
    (curve("ceil", per=1, every=5, offset=1, counter="case"), "value", "{ceil((case + 1) ÷ 5)}"),
    (curve("decay", x1=5, x2=1000), "up", "{ceil(5 × level ÷ (1000 + level))}"),
    (curve("add", per=2, counter="tier"), "value", "{2 per tier}"),
    (curve("addDecay", per=1), "value", "{1 per level}"),
    (curve("add", per=0.0125), "value", "{0.0125 per level}"),
    (curve("add", per=1500), "multi", "{1 + 15 per level}"),
    (curve("decay", x1=40, x2=70), "multi", "{1 + 0.4 × level ÷ (70 + level)}"),
    (curve("cheaper", per=1), "value", "{100 × (1 − 1 ÷ (1 + 1 × level ÷ 100))}"),
    (curve("power", per=3), "value", "{3^level}"),
    (curve("power", per=1.15, base=619, offset=-12, counter="depth"), "value", "{619 × 1.15^(depth − 12)}"),
    (curve("decay", x1=50, x2=10, base=10), "value", "{10 + 50 × level ÷ (10 + level)}"),
    (curve("decay", x1=-200, x2=50, base=100), "value", "{100 − 200 × level ÷ (50 + level)}"),
    (curve("intervalAdd", x1=1, x2=10), "value", "{1 + 1 per 10 levels}"),
    (curve("intervalAdd", x1=0, x2=10), "value", "{1 per 10 levels}"),
    (curve("intervalAdd", x1=1, x2=10), "multi", "{1.01 + 0.01 per 10 levels}"),
    (curve("intervalAdd", x1=2, x2=2, counter="wish"), "value", "{2 + 1 per 2 wishes}"),
    (curve("decay", x1=20, x2=350, offset=-1), "value", "{20 × (level − 1) ÷ (350 + level − 1)}"),
    (curve("add", per=2, offset=-1), "value", "{2 per (level − 1)}"),
    (curve("add", per=7.5, base=42.5, round="down"), "value", "{floor(42.5 + 7.5 per level)}"),
    (curve("charm", x1=20, x2=1000), "value",
     "{min(20 + 1000 × level ÷ (50 + level), 1000) + 1000 × level ÷ (900 + level)}"),
    (curve("formula", formula="max(1 + pow(L, 0.5) / 100, 1)", counter="high score"), "value",
     "{max(1 + high score^0.5 ÷ 100, 1)}"),
    (curve("formula", formula="max(1, pow(1.2, L - 1))"), "value", "{max(1, 1.2^(level − 1))}"),
    (curve("formula", formula="13 * floor(L / 10)", counter="total waves"), "multi",
     "{1 + (13 × floor(total waves ÷ 10)) ÷ 100}"),
]


@pytest.mark.parametrize(("one", "form", "text"), CASES)
def test_the_notation_matches_module_per_level(one: PerLevel, form: str, text: str) -> None:
    assert curve_text(one, form) == text


def test_the_curve_holds_only_what_it_was_given() -> None:
    # The gadget reads these keys; a blank base or a default counter written
    # out would be a field it has to treat as meaning nothing.
    assert curve("add", per=20.0).published() == {"kind": "add", "per": 20}
    assert curve("decay", x1=40, x2=70, counter="tier").published() == {"kind": "decay", "x1": 40, "x2": 70, "counter": "tier"}


def test_a_curve_missing_a_coefficient_is_refused() -> None:
    with pytest.raises(ValueError, match="needs x2"):
        curve("decay", x1=40)
    with pytest.raises(ValueError, match="no per-level curve"):
        curve("bigBase", per=1)  # type: ignore[arg-type]  # a kind the type does not hold, refused at run time
    with pytest.raises(ValueError, match="no fill form"):
        curve_text(curve("add", per=1), "total")


def test_per_level_still_writes_what_it_wrote() -> None:
    assert per_level(10) == "{10 per level}"
    assert per_level(10, 50) == "{50 + 10 per level}"
    assert per_level(0.05) == "{0.05 per level}"


def test_a_repeating_fraction_is_cut_and_an_exact_one_is_not() -> None:
    assert notation_figure(16.333333333333332) == "16.33"
    assert notation_figure(123456.789) == "123457"
    assert notation_figure(0.000125) == "0.000125"
    assert notation_figure(1234567) == "1234567"


def test_a_curve_may_carry_a_formula_over_the_level() -> None:
    assert curve("add", per=5, formula="L * 50").formula == "L * 50"
    assert "formula" not in curve("add", per=5).published()


def test_a_formula_curve_needs_its_formula() -> None:
    with pytest.raises(ValueError, match="formula"):
        curve("formula")
