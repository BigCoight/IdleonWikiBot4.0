"""Turning a changed fragment of a rule into a sentence.

The rule this whole module answers to is that a reading may never say more than
its fragment does. Most of what is pinned here is a shape that must *not* get a
reading.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.diff import fragment_parser, reading
from idleonwikibot.core.diff.canonical import invented
from idleonwikibot.core.diff.logic import diff_rules
from idleonwikibot.core.diff.term_edit import TermEdit

CRYSTAL_ADDED = (
    "+ (Companions(171 = Armadillo) + CardBonus(14 = + { % Crystal Mob Spawn Chance))"
)
CRYSTAL_REMOVED = "* (1 + CardBonus(14 = + { % Crystal Mob Spawn Chance) / 100)"


# ----------------------------------------------------------------------
# the shapes that do read


def test_the_crystal_spawn_change_reads_as_prose() -> None:
    added = reading.read(CRYSTAL_ADDED)
    removed = reading.read(CRYSTAL_REMOVED)
    assert added == (
        "Companions 171 (Armadillo) and CardBonus 14 (+{% Crystal Mob Spawn "
        "Chance), additive"
    )
    assert removed == (
        "CardBonus 14 (+{% Crystal Mob Spawn Chance), as a percentage bonus"
    )


def test_a_fragment_with_two_references_names_both_of_them() -> None:
    # The failure this guards against is a sentence that reads as complete
    # while covering half the expression. The added fragment above brings in a
    # companion *and* keeps the card bonus; naming only the companion would be
    # a smaller, wronger sentence than the maths it replaced.
    said = reading.read(CRYSTAL_ADDED)
    assert said is not None
    assert "Companions 171" in said
    assert "CardBonus 14" in said


@pytest.mark.parametrize(
    ("fragment", "expected"),
    [
        ("+ CompLV2(143)", "CompLV2(143), additive"),
        ("* max(1, RoyalG(\"a\", 1, 0))", 'RoyalG("a", 1, 0), as a multiplier, floored at 1'),
        ("* (1 + Shrine(6 = Crescent) / 100)", "Shrine 6 (Crescent), as a percentage bonus"),
        ("+ 30 * CompLV2(2)", "CompLV2(2), additive, 30 per unit"),
        ("+ min(1, CompLV2(28))", "CompLV2(28), additive, capped at 1"),
        ("* (1 + 24 * Spelunk(\"x\", 67, 0))", 'Spelunk("x", 67, 0), as a multiplier, 24 per unit'),
        ("* (1 / (1 + Talent(1, 5 = Q) / 100))", "Talent 1, 5 (Q), as a percentage reduction"),
    ],
)
def test_the_recognised_shapes(fragment: str, expected: str) -> None:
    assert reading.read(fragment) == expected


def test_two_multipliers_in_one_fragment_are_two_clauses() -> None:
    # `* max(1, A) * (1 + B / 100)` is two bonuses arriving together. Calling
    # it one thing would mean choosing which one the sentence is about.
    said = reading.read('* max(1, getbonus2(1, 2, 3)) * (1 + Spelunk("x", 5, 0) / 100)')
    assert said == (
        "getbonus2(1, 2, 3), as a multiplier, floored at 1; "
        'Spelunk("x", 5, 0), as a percentage bonus'
    )


def test_the_operator_may_sit_at_either_end() -> None:
    # Which end it lands on is the term matcher's choice of where to open the
    # run, not anything the game did.
    assert reading.read("* max(1, RoyalG(\"a\", 3, 0))") == reading.read(
        "max(1, RoyalG(\"a\", 3, 0)) *"
    )


def test_a_retuned_constant_reads_without_needing_a_shape() -> None:
    assert reading.retuned("32", "43") == "a constant, 32 becomes 43"
    assert reading.retuned("pb", "qb") is None


# ----------------------------------------------------------------------
# the shapes that must not read


@pytest.mark.parametrize(
    "fragment",
    [
        "RoyalG(\"StatueBon\", 2, 0) / 100) * (1 +)",  # a slice with loose brackets
        "0) + Spelunk(\"ShopUpgBonus\", 64)",
        "if t >= 52 : save.DNSM.X = (10 * save.DNSM.X)",  # statements, not a term
        "s = 0 save.Spelunk[1] = 3",
        "+ +",
        "round",
        "then floor",
    ],
)
def test_a_fragment_that_is_not_one_whole_term_keeps_its_raw_form(
    fragment: str,
) -> None:
    assert reading.read(fragment) is None


def test_a_parsed_fragment_with_no_settled_shape_still_gets_no_reading() -> None:
    # This one parses cleanly. There is no reading because "some arithmetic
    # happened to a bonus" is not something worth a sentence, and guessing at
    # which kind would be the invention the module refuses.
    assert fragment_parser.parse("+ pow(CompLV2(2), 1.5)") is not None
    assert reading.read("+ pow(CompLV2(2), 1.5)") is None


def test_a_bare_string_is_not_named_as_though_it_were_a_bonus() -> None:
    assert reading.read('+ "CardLv"') is None


# ----------------------------------------------------------------------
# the game's own text


def test_the_placeholder_syntax_is_respaced_and_not_reworded() -> None:
    # `+{% Crystal Mob Spawn Chance` is the game's own placeholder syntax; the
    # tokeniser opens it up and this closes it again. Nothing else changes.
    assert reading.tidy("+ { % Crystal Mob Spawn Chance") == "+{% Crystal Mob Spawn Chance"
    assert reading.tidy("Crystal Mob Spawn Chance") == "Crystal Mob Spawn Chance"


# ----------------------------------------------------------------------
# compiler temporaries


@pytest.mark.parametrize("token", ["pb", "qb", "o", "u", "_", "e", "t"])
def test_a_short_name_with_no_digits_is_the_compilers(token: str) -> None:
    assert invented(token)


@pytest.mark.parametrize("token", ["Lv0", "C2", "W6", "if", "in", "is", "or", "save"])
def test_a_name_the_game_uses_is_not(token: str) -> None:
    # `Lv0` is 103 sites of real game data and would be swallowed by the
    # substring mask the rule-level comparison uses. Judged whole, and only
    # without digits, it survives.
    assert not invented(token)


def test_a_renamed_temporary_is_not_reported_as_an_edit() -> None:
    # `__cast(x, pb)` in one build is `__cast(x, qb)` in the next: the class
    # name is minified and reshuffles every build. Before this, a rule that
    # changed for a real reason also reported every temporary the compiler
    # renumbered.
    result = diff_rules(
        {"Fn.R": "return __cast(save.X, pb) * 2"},
        {"Fn.R": "return __cast(save.X, qb) * 3"},
    )
    edits = result.changed[0].edits()
    assert [(e.kind, e.before, e.after) for e in edits] == [("retuned", "2", "3")]


def test_the_count_of_unread_fragments_is_reported() -> None:
    result = diff_rules(
        {"Fn.A": "return 5", "Fn.B": "return t = 1"},
        {"Fn.A": "return 5 + CompLV2(2)", "Fn.B": "return t = 1 if x else 2"},
    )
    tally = result.readings()
    # Three buckets, and they account for every edit between them. A rule shown
    # whole contributes its edits to `whole` and prints none of them, so leaving
    # that bucket out would make the report's arithmetic stop closing.
    assert tally.total == sum(len(change.edits()) for change in result.changed)
    assert tally.read + tally.raw + tally.whole == tally.total
    assert f"{tally.read} of {tally.total} changes read as prose" in result.render()


def test_the_maths_is_printed_whether_or_not_there_is_a_reading() -> None:
    read = TermEdit("added", after="+ CompLV2(2)")
    unread = TermEdit("added", after="0) + CompLV2(2)")
    assert read.lines() == ["Added    CompLV2(2), additive", "           + CompLV2(2)"]
    assert unread.lines() == ["Added    0) + CompLV2(2)"]


# ----------------------------------------------------------------------
# one term per line


def test_a_fragment_holding_two_bonuses_is_split_into_two_terms() -> None:
    # While the companion and the card bonus share a line, the line cannot say
    # that only one of them is new and the other has merely moved.
    assert reading.terms(CRYSTAL_ADDED) == [
        "+ Companions(171 = Armadillo)",
        "+ CardBonus(14 = + { % Crystal Mob Spawn Chance)",
    ]


def test_a_split_term_keeps_the_brackets_its_arithmetic_needs() -> None:
    # `* 1 + X / 100` is a different number from `* (1 + X / 100)`. The brackets
    # go back in by precedence rather than by being remembered, so a term that
    # needs none does not gain any.
    assert reading.terms("* (1 + Stamp(4) / 100) * max(1, Comp(9))") == [
        "* (1 + Stamp(4) / 100)",
        "* max(1, Comp(9))",
    ]


def test_the_operator_leads_every_term_whichever_end_it_was_on() -> None:
    # Which end the term matcher leaves it on says nothing about the game.
    assert reading.terms("Companions(31) +") == ["+ Companions(31)"]
    assert reading.terms("+ Companions(31)") == ["+ Companions(31)"]


def test_a_subtracted_sum_keeps_the_sign_each_term_actually_carries() -> None:
    # `- (A - B)` is `- A` and `+ B`. Flattening without tracking the sign would
    # put both under the leading `-` and report a wrong number, not an untidy
    # one.
    assert reading.terms("- (Alpha(1) - Beta(2))") == ["- Alpha(1)", "+ Beta(2)"]


def test_a_divisor_is_not_split_because_it_does_not_distribute() -> None:
    # `/ (A * B)` is not `/ A / B`, and there is no honest way to put those on
    # two lines. It stays one term.
    assert reading.terms("/ (Alpha(1) * Beta(2))") is None


def test_a_fragment_that_is_not_a_term_splits_into_nothing() -> None:
    assert reading.terms("if t >= 52 : x") is None


# ----------------------------------------------------------------------
# a move is not an add and a remove


def test_a_term_that_only_changed_shape_reads_as_a_move() -> None:
    # Verified against the live formula: CardBonus 14 is still in
    # `ArbitraryCode.CrystalSpawn` after 1.20, inside the shared crystal-spawn
    # pool. Reported as a removal it would tell a reader the card no longer
    # helps crystal spawn, which is false.
    said = reading.moved(CRYSTAL_REMOVED, "+ CardBonus(14 = + { % Crystal Mob Spawn Chance)")
    assert said == (
        "CardBonus 14 (+{% Crystal Mob Spawn Chance), "
        "no longer as a percentage bonus; now additive"
    )


def test_a_move_says_nothing_about_where_the_term_went() -> None:
    # A fragment does not know its neighbours. Naming the sum it joined would be
    # inventing, so the reading is the two shapes and nothing else.
    said = reading.moved(CRYSTAL_REMOVED, "+ CardBonus(14 = + { % Crystal Mob Spawn Chance)")
    assert said is not None and "pool" not in said and "Crystal Mob" in said


def test_two_terms_are_the_same_object_when_they_name_the_same_calls() -> None:
    assert reading.named("+ CardBonus(14 = x)") == reading.named(
        "* (1 + CardBonus(14 = x) / 100)"
    )


def test_a_term_that_gained_a_second_call_is_not_the_same_object() -> None:
    # `+ A` and `+ A * B` share a call. They are an addition, not a move, and
    # matching on any shared call rather than on all of them would say otherwise.
    assert reading.named("+ Alpha(1)") != reading.named("+ Alpha(1) * Beta(2)")


def test_a_fragment_naming_no_call_is_never_matched_as_a_move() -> None:
    # Two bare constants are not the same object just because neither names one.
    assert reading.named("+ 5") is None


ARCADE = (
    'else if t >= 70 then round(max(0.6, 1 - StampBonus("GoldBallz") / 100)'
    " * (20 + (10 * save.ArcadeUpg[floor(t)]"
    " + pow(save.ArcadeUpg[floor(t)], 1.92))))"
)


class TestAWholeBranch:
    """A conditional clause is not a term, and it is not nothing either."""

    def test_the_condition_is_the_sentence(self) -> None:
        # The maths parses on its own; what it has no reading for is the body,
        # because the four shapes that get named are all bonuses and this is a
        # price. So the branch says which branch it is and stops there.
        assert reading.read(ARCADE) == "a branch for `t >= 70`, reading:"

    def test_each_read_gets_a_line_with_the_maths_that_is_only_about_it(self) -> None:
        # The largest subtree still holding that one reference, so nothing is
        # chosen and nothing is described -- every character is the build's.
        assert reading.beneath(ARCADE) == (
            '`StampBonus("GoldBallz")` -- in `max(0.6, 1 - StampBonus("GoldBallz") / 100)`',
            "`save.ArcadeUpg[floor(t)]` -- in `10 * save.ArcadeUpg[floor(t)]`",
            "`save.ArcadeUpg[floor(t)]` -- in `pow(save.ArcadeUpg[floor(t)], 1.92)`",
        )

    def test_an_ordinary_term_has_nothing_beneath_it(self) -> None:
        assert reading.beneath("+ Companions(171 = Armadillo)") == ()

    def test_a_branch_that_reads_nothing_gets_no_sentence(self) -> None:
        # The matcher's cut with a call's brackets missing. "A branch that reads
        # nothing" is not a finding.
        assert reading.read("if i == 0 or t == 1 and i == 5 then floor") is None

    def test_half_a_branch_is_not_a_term_however_its_brackets_close(self) -> None:
        # 52 of the 70 balanced fragments holding one of the rewriter's own
        # words are this: a slice through a statement whose brackets happen to
        # balance, printed in bold as a finding.
        half = 'if Spelunk("ShopUpgBonus", 51, 0) >= 1 then 1000000000000000000000 else'
        assert reading.holds_word(half)
        assert fragment_parser.parse(half) is None
        assert not TermEdit("added", after=half).isolated

    def test_a_keyword_is_not_a_name(self) -> None:
        # `primary` accepted any identifier-shaped token, so a bare `and` parsed
        # as a reference to something called `and`.
        for word in ("and", "return", "else"):
            assert fragment_parser.parse(word) is None

    def test_a_condition_may_sit_inside_its_own_brackets(self) -> None:
        # The rewriter writes `if(A == 1 and B == 2)`, and an expression parser
        # stops dead on the first `==`.
        assert fragment_parser.parse("if(Fn(1) == 1 and t == 25) then save.A[2]") is not None
