"""Tests for flagging and counting the engine garbage that survives the pass.

Also the corpus regression: the whole point of the simplify pass is measured by
what it leaves behind, so the residue total over the real 1.19 bundle is asserted
here. A change to that number is a change to how much the pass cleans up, and
should be looked at rather than slip through.
"""

from __future__ import annotations

import pytest

from idleonwikibot.logic.report import Decipherer
from idleonwikibot.logic.residue import PATTERNS, counts, residue, residue_of


class TestResidueFlags:
    def test_a_clean_rule_has_no_residue(self) -> None:
        assert residue("return 1 + save.Foo * 2") == []

    def test_an_engine_cast_is_flagged(self) -> None:
        assert "engine-cast" in residue("return n.__cast(save.Actor[3], y)._GenINFO[5]")

    def test_a_hasownproperty_guard_is_flagged(self) -> None:
        assert residue('if !Object.prototype.hasOwnProperty.call(save.DNSM, "A"):') == [
            "has-own-property"
        ]

    def test_counts_include_a_pattern_nothing_matched(self) -> None:
        found = counts(residue_of({"A.clean": "return 1"}))
        assert found["engine-cast"] == 0
        assert sorted(found) == sorted(PATTERNS)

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
def rules(real_decipherer: Decipherer) -> dict[str, str]:
    """Every rule of the *installed* build, as rewritten today.

    Not a pinned corpus, despite what this used to claim. ``Decipherer``'s
    ``version`` argument selects annotation overrides; the source is always
    ``load_bundle()``, which reads whatever Steam has on disk. So these numbers
    move when the game patches, and an assertion on an exact count is an
    assertion about today's build rather than about this code.

    Pinning it properly needs an archived bundle to decipher instead -- Task 16.

    Built from the shared ``real_decipherer`` session fixture, which is the one
    place the bundle is actually parsed -- rewriting every rule from the same
    already-parsed tree is cheap; re-parsing 24 MB of JavaScript five times over
    the suite was not.
    """
    from idleonwikibot.logic.rules import rules_of

    return rules_of(real_decipherer)


class TestTheRealCorpus:
    """Against the installed build; skipped without the game.

    Observed 1.19 (build 23860451): 997 rules, 266 with residue.
    Observed build 24933264, 2026-08-26: 1,070 rules, 276 with residue -- the
    whole increase is the new `RoyalG` function's 63 rules plus 10 elsewhere.
    """

    pytestmark = pytest.mark.slow

    def test_the_corpus_is_not_catastrophically_short(self, rules: dict[str, str]) -> None:
        # An exact count used to be asserted here, against a corpus that was never
        # actually pinned to a version -- so a game patch failed the build for no
        # fault of the code. What is worth catching is extraction collapsing, which
        # looks like a corpus an order of magnitude short, not one 7% longer.
        assert len(rules) >= 900

    def test_residue_stays_a_minority_of_the_corpus(self, rules: dict[str, str]) -> None:
        # A proportion, not a count, for the same reason. A regression in a
        # transform pushes this up sharply; a patch adding rules moves it barely.
        # 266/997 = 26.7% on 1.19; 276/1070 = 25.8% on build 24933264.
        flagged = residue_of(rules)
        assert len(flagged) / len(rules) <= 0.35

    def test_no_raw_logical_operators_survive(self, rules: dict[str, str]) -> None:
        # `&&`/`||` are fully handled; a survivor would mean a shape slipped past
        # the short-circuit and notation passes.
        assert not [name for name, body in rules.items() if "&&" in body or "||" in body]

    def test_the_atom_bonuses_rule_reads_as_pseudocode(self, rules: dict[str, str]) -> None:
        # The rule the maintainer quoted, and the acceptance criterion for this task: the loop
        # idiom, the container alias and the chained assignment are all gone.
        body = rules["AtomCollider.AtomBonuses"]
        assert "for s in range(9):" in body
        assert "for s in range(len(save.Meals[0])):" in body
        assert "cache.DNSM.AtomBonCalc1 = 0" in body
        assert " = cache.DNSM\n" not in body  # the `e = cache.DNSM` alias is gone
        assert "i++" not in body  # the loop counters are gone
        assert "&&" not in body

    def test_the_atom_bonuses_rule_carries_task_11s_shorthands(self, rules: dict[str, str]) -> None:
        # The three the maintainer named as this task's acceptance: the guard says
        # what it is asking, the accumulator is augmented, and the bracket that
        # wrapped a whole right-hand side is gone.
        body = rules["AtomCollider.AtomBonuses"]
        assert "if cache.DNSM.AtomBonCalc1 is not set:" in body
        assert "cache.DNSM.AtomBonCalc2 += 1" in body
        assert "cache.DNSM.AtomBonDN = save.Atoms[floor(t)] * CustomLists" in body
        assert "elif t == 8:" in body  # `else:` holding a lone `if`

    def test_the_closed_categories_are_reported_as_zero(self, rules: dict[str, str]) -> None:
        # Not merely absent. "No rule writes `hasOwnProperty` any more" and "the
        # detector stopped looking" have to be told apart after a game patch.
        found = counts(residue_of(rules))
        assert found["has-own-property"] == 0
        # Task 27 closed the constructors: every `new l()` is now `new
        # StringMap()`, because the bundle registers the class under that name.
        assert found["engine-constructor"] == 0
        assert set(found) == set(PATTERNS)

    def test_a_named_engine_class_is_no_longer_a_leaked_namespace(
        self, rules: dict[str, str]
    ) -> None:
        # The category went in before the fix so the before and after were both
        # measured: 95 rules carried a minified receiver, and what survives is
        # methods on values the formula computed -- an actor, a string, an array
        # -- which have no name to give them.
        assert counts(residue_of(rules))["engine-namespace"] <= 6

    def test_no_haxe_cast_ever_loses_its_receiver(
        self, rules: dict[str, str]
    ) -> None:
        # Decision 61. `js.Boot` is the one class Task 27 refuses to name, so
        # every `__cast` in the corpus still reads `n.__cast`. Asserted as a
        # ratio rather than as a count of sites: a site count also moves when a
        # dead `X = X` holding a cast is dropped, or when a loop bound holding
        # one is folded into its header, and neither of those is the thing this
        # is guarding.
        total = sum(body.count("__cast(") for body in rules.values())
        received = sum(body.count("n.__cast(") for body in rules.values())
        assert total > 400
        assert received == total

    def test_the_cast_category_still_covers_the_same_rules(
        self, rules: dict[str, str]
    ) -> None:
        assert counts(residue_of(rules))["engine-cast"] == 136
