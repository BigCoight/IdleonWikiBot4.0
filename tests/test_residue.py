"""Tests for flagging and counting the engine garbage that survives the pass.

Also the corpus regression: the whole point of the simplify pass is measured by
what it leaves behind, so the residue total over the real 1.19 bundle is asserted
here. A change to that number is a change to how much the pass cleans up, and
should be looked at rather than slip through.
"""

from __future__ import annotations

import pytest

from logic.residue import residue, residue_of


class TestResidueFlags:
    def test_a_clean_rule_has_no_residue(self) -> None:
        assert residue("return 1 + save.Foo * 2") == []

    def test_an_engine_cast_is_flagged(self) -> None:
        assert "engine-cast" in residue("return n.__cast(save.Actor[3], y)._GenINFO[5]")

    def test_a_hasownproperty_guard_is_flagged(self) -> None:
        assert residue('if !Object.prototype.hasOwnProperty.call(save.DNSM, "A"):') == [
            "has-own-property"
        ]

    def test_a_surviving_loop_and_counter_are_flagged(self) -> None:
        flags = residue("for (Cond):\n    s = i++")
        assert flags == ["post-increment", "uncounted-loop"]

    def test_a_range_loop_is_not_flagged_as_uncounted(self) -> None:
        assert "uncounted-loop" not in residue("for s in range(9):\n    save.X = s")

    def test_residue_of_lists_only_the_rules_that_have_any(self) -> None:
        flags = residue_of({"A.clean": "return 1", "B.dirty": "return __cast(x)"})
        assert "A.clean" not in flags
        assert flags["B.dirty"] == ["engine-cast"]


@pytest.fixture(scope="module")
def rules() -> dict[str, str]:
    """Every 1.19 rule as rewritten today; the corpus these regressions watch."""
    from logic.report import Decipherer
    from logic.rules import rules_of

    try:
        return rules_of(Decipherer("1.19"))
    except Exception:  # pragma: no cover - game not installed
        pytest.skip("game bundle not available")


class TestTheRealCorpus:
    """Measured against the 1.19 bundle on 2026-08-25; skipped without the game."""

    def test_the_corpus_is_the_expected_size(self, rules: dict[str, str]) -> None:
        assert len(rules) == 997

    def test_the_residue_total_is_what_was_measured(self, rules: dict[str, str]) -> None:
        # 266 of 997 on 2026-08-25. A regression in a transform shows up here as a
        # jump; a new game pattern after a patch shows up as a jump too. Either way
        # the number is meant to be looked at, not silently drift.
        flagged = residue_of(rules)
        assert 255 <= len(flagged) <= 275

    def test_no_raw_logical_operators_survive(self, rules: dict[str, str]) -> None:
        # `&&`/`||` are fully handled; a survivor would mean a shape slipped past
        # the short-circuit and notation passes.
        assert not [name for name, body in rules.items() if "&&" in body or "||" in body]

    def test_the_atom_bonuses_rule_reads_as_pseudocode(self, rules: dict[str, str]) -> None:
        # The rule the maintainer quoted, and the acceptance criterion for this task: the loop
        # idiom, the container alias and the chained assignment are all gone.
        body = rules["AtomCollider.AtomBonuses"]
        assert "for s in range(9):" in body
        assert "for s in range(save.Meals[0].length):" in body
        assert "save.DNSM.AtomBonCalc1 = 0" in body
        assert " = save.DNSM\n" not in body  # the `e = save.DNSM` alias is gone
        assert "i++" not in body  # the loop counters are gone
        assert "&&" not in body
