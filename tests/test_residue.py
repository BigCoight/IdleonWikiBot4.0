"""Tests for flagging and counting the engine garbage that survives the pass.

Also the corpus regression: the whole point of the simplify pass is measured by
what it leaves behind, so the residue total over the real 1.19 bundle is asserted
here. A change to that number is a change to how much the pass cleans up, and
should be looked at rather than slip through.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.logic.residue import PATTERNS, counts, residue, residue_of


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
        # A loop the range idiom could not count now reaches the page as
        # `while cond:` rather than the compiler's own `for (cond):`, so
        # that is the spelling the flag looks for.
        flags = residue("while Cond:\n    s = i++")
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

    Pinning it properly needs an archived bundle to decipher instead.

    Built from the shared ``real_decipherer`` session fixture, which is the one
    place the bundle is actually parsed -- rewriting every rule from the same
    already-parsed tree is cheap; re-parsing 24 MB of JavaScript five times over
    the suite was not.
    """
    from idleonwikibot.core.logic.rules import rules_of

    return rules_of(real_decipherer)


def _is_whole(name: str) -> bool:
    """Whether a rule is a whole function rather than one arm of a dispatch.

    A rule is keyed ``function.key``, and task A115 files a function with no
    dispatch in it under its own name twice. No branch key in the corpus equals
    its own function's name, so the key says which kind a rule is and nothing
    had to be saved to tell them apart.
    """
    function, _, key = name.partition(".")
    return function == key


def _whole(rules: dict[str, str]) -> dict[str, str]:
    """The rules that are a whole function."""
    return {name: body for name, body in rules.items() if _is_whole(name)}


def _branches(rules: dict[str, str]) -> dict[str, str]:
    """The rules that are one arm of a dispatch."""
    return {name: body for name, body in rules.items() if not _is_whole(name)}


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
        # The loop idiom, the container alias and the chained assignment are
        # all gone.
        body = rules["AtomCollider.AtomBonuses"]
        assert "for s in range(9):" in body
        assert "for s in range(len(save.Meals[0])):" in body
        assert "cache.DNSM.AtomBonCalc1 = 0" in body
        assert " = cache.DNSM\n" not in body  # the `e = cache.DNSM` alias is gone
        assert "i++" not in body  # the loop counters are gone
        assert "&&" not in body

    def test_the_atom_bonuses_rule_carries_task_11s_shorthands(self, rules: dict[str, str]) -> None:
        # The guard says what it is asking, the accumulator is augmented, and
        # the bracket that wrapped a whole right-hand side is gone.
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
        # The constructors are closed: every `new l()` reads `new StringMap()`,
        # because the bundle registers the class under that name.
        assert found["engine-constructor"] == 0
        assert set(found) == set(PATTERNS)

    def test_a_named_engine_class_is_no_longer_a_leaked_namespace(
        self, rules: dict[str, str]
    ) -> None:
        # The category went in before the fix so the before and after were both
        # measured: 95 rules carried a minified receiver, and what survives is
        # methods on values the formula computed -- an actor, a string, an array
        # -- which have no name to give them.
        #
        # Branch rules only. The two kinds are counted apart because they grow
        # for different reasons: this number moves when a dispatching function
        # gains arms, and the whole-function one below moves when the corpus
        # takes in another function. A single bound over both cannot say which
        # happened, and reports the corpus growing as this category leaking.
        #
        # 5 rules on the last corpus before task A112 and A22 on the one after,
        # unmoved by task A115's hundred whole functions. The receiver is the
        # enclosing function's own parameter in 20 of the 22 -- `AdjustImgInst(t,
        # i)` calls `t.set_scaleX`, `GrowImgInstREAL(e, ...)` calls `e.get_width`
        # on the image it was handed -- is assigned in the rule body in
        # `createPolygon.MbsWireframe`, and in `mapToList.keys` is the
        # `var i = []` the function declares before the branch this rule is.
        # None is the thing the bound exists for: a receiver bound to nothing
        # anywhere, `c.getCurrentSceneName()` with no `c` in sight.
        assert counts(residue_of(_branches(rules)))["engine-namespace"] <= 22

    def test_a_whole_function_rule_leaks_no_more_of_them_than_its_six(
        self, rules: dict[str, str]
    ) -> None:
        # 6 of the 100 whole functions carry one, and each receiver is either
        # the function's own parameter -- `IsPointInPolygon(e, t)` splits both
        # of the strings it was handed, `BinaryTXT(e)` reads `e.charAt`,
        # `CreateDmgPixel(e, t, i)` asks the monster it was given for its
        # position -- or a local the body assigns above the call:
        # `CastAttackofID1`'s `g` and `r`, `linesofText`'s `n`.
        #
        # A whole function keeps every parameter, since it spends none on a
        # dispatch key, so this category is where a function that takes an actor
        # and works on it lands. That is the shape, not a leak.
        assert counts(residue_of(_whole(rules)))["engine-namespace"] <= 6

    def test_a_leaked_namespace_would_come_from_a_function_nobody_has_read(
        self, rules: dict[str, str]
    ) -> None:
        # Neither count above can tell a seventeenth `GrowImgInstREAL` origin
        # from a genuinely unnamed receiver in a function nobody has looked at,
        # and the second is the one worth the morning after a game patch. So the
        # functions are named: every one here has had each of its receivers read
        # and placed, and a new name failing this is the signal.
        pattern = PATTERNS["engine-namespace"]
        carrying = {name.partition(".")[0] for name, body in rules.items() if pattern.search(body)}
        assert carrying <= {
            "AdjustImgInst",
            "BinaryTXT",
            "Breeding",
            "CastAttackofID1",
            "CreateDmgPixel",
            "DoActionOnActor",
            "GiveItem",
            "GrowImgInstREAL",
            "IsPointInPolygon",
            "Thingies",
            "createPolygon",
            "linesofText",
            "mapToList",
        }

    def test_no_haxe_cast_reaches_a_page(self, rules: dict[str, str]) -> None:
        # It used to reach 414 sites across 136 rules, every one of them
        # `n.__cast(x, Pa)` -- the cast is dropped rather than qualified: it is
        # the compiler proving a type to itself, and 38 characters of every read
        # of an actor.
        assert sum(body.count("__cast(") for body in rules.values()) == 0

    def test_no_behaviour_is_fetched_on_a_page(self, rules: dict[str, str]) -> None:
        # `x.behaviors.getBehavior("ActorEvents_713")` is `x.ActorEvents_713`.
        # Measured on 1.20b: 18 behaviours and 18 `PixelHelperActor` slots pair
        # one to one, so the fetch says nothing the name does not.
        assert sum(body.count("getBehavior(") for body in rules.values()) == 0

    def test_the_cast_category_now_covers_nothing(
        self, rules: dict[str, str]
    ) -> None:
        # 136 rules before. Residue is what the pass could not turn into game
        # logic; this one it can, so the category empties rather
        # than the count being adjusted.
        assert counts(residue_of(rules))["engine-cast"] == 0
