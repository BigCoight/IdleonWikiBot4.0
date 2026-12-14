"""A rule shown whole carries one read of the game per line.

Showing a rule whole stopped the term matcher printing `* (1 +)` as a finding.
It did not make the change findable: `ArbitraryCode.KillPerKill` was 3,580
characters of unwrapped line to find the 80 that moved.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from idleonwikibot.core.diff import fragment_nodes, fragment_parser, reading
from idleonwikibot.core.diff.whole import SAME, marked
from idleonwikibot.core.logic.layout import reads_the_game, wrap
from idleonwikibot.core.logic.tokens import _tokens


class TestWhatCountsAsOneThing:
    """The three worked cases that pin the rule."""

    def test_a_bonus_scaled_by_a_number_is_one_thing(self) -> None:
        line = "cache.DNSM.SailzArtiBonusL[25] = 2 * cache.DNSM.SailzArtiBonusL[25]"
        assert wrap(line) == line

    def test_a_bonus_divided_by_a_number_is_one_thing(self) -> None:
        # `/ 500` on a line of its own is not a mathematical object.
        assert wrap("cache.DNSM.HoleozDNm / 500") == "cache.DNSM.HoleozDNm / 500"

    def test_two_reads_multiplied_are_two_things(self) -> None:
        line = 'return max(0, save.Meals[0][73] - 75) * Summoning2("Bonus", t, 0)'
        assert wrap(line).splitlines() == [
            "return max(0, save.Meals[0][73] - 75)",
            '    * Summoning2("Bonus", t, 0)',
        ]

    def test_the_assignment_target_is_not_one_of_the_factors(self) -> None:
        # `X = 2 * X` is one bonus doubled. Counting the name on the left makes
        # it two reads and splits a statement that reads fine as one line.
        line = "save.Thing = 2 * save.Thing"
        assert wrap(line) == line

    def test_an_augmented_assignment_hides_its_target_too(self) -> None:
        line = 'cache.DNSM.HoleozDN += Holes("CosmoBonusQTY", 0, 0) / 100'
        assert wrap(line) == line


class TestWhatIsAReadOfTheGame:
    def test_a_save_or_cache_path_is(self) -> None:
        assert reads_the_game("save.Meals[0][73]")
        assert reads_the_game("cache.DNSM.KpKDumm")
        assert reads_the_game("CustomLists.AnvilProductionInfo[2]")

    def test_a_named_call_is(self) -> None:
        assert reads_the_game('RoyalG("StatueBon", 2, 0)')

    def test_arithmetic_is_not(self) -> None:
        assert not reads_the_game("max(1, floor(t / 4))")
        assert not reads_the_game("pow(2.8 + t / 3.55, t)")

    def test_the_language_and_the_engine_are_not(self) -> None:
        # `return (` and `if (` match anything shaped like a call, and an
        # engine cast says nothing about what is being cast.
        assert not reads_the_game("return (4 + t)")
        assert not reads_the_game("__cast(t, qb)")

    def test_a_name_nobody_has_classified_counts_as_a_read(self) -> None:
        # Fail towards splitting. A function the next patch introduces gets its
        # own line rather than being folded silently into another bonus.
        assert reads_the_game("SomethingTheGameAddedLater(3)")


class TestWhatIsLeftAlone:
    def test_a_rule_whose_lines_are_short_renders_exactly_as_today(self) -> None:
        body = "if x:\n    a = 1\nreturn save.Thing / 100"
        assert wrap(body) == body

    def test_half_a_statement_is_not_wrapped(self) -> None:
        # The renderer breaks a long `for` across lines, so a line can open a
        # bracket it does not close. Half a statement has no depth to measure.
        line = "for (r = a.engine * save.Thing * Talent(1, 9)"
        assert wrap(line) == line

    def test_a_sum_is_not_broken(self) -> None:
        # The compiler writes a sum as a right-nested chain that never returns
        # to depth zero, so there is nothing at the top level to break at.
        line = "return (1 + (Talent(1, 9) + (Companions(4) + save.Thing)))"
        assert wrap(line) == line


def test_wrapping_a_line_rebuilds_it_word_for_word(newest_export: Callable[[], Path]) -> None:
    # The property that makes this a rewrapping rather than an edit, asserted
    # over every rule of the installed build rather than over an example.
    rules = json.loads(
        (newest_export() / "logic" / "_rules.json").read_text(encoding="utf-8")
    )
    split = 0
    for rule in rules.values():
        for line in rule["formula"].splitlines():
            shown = wrap(line).splitlines()
            split += len(shown) > 1
            assert " ".join(one.strip() for one in shown) == " ".join(line.split())
    assert split > 300, "the wrapping should be reaching a few hundred lines"


def test_the_stored_rules_are_not_reformatted(newest_export: Callable[[], Path]) -> None:
    # `_rules.json` is what the logic diff compares and it is
    # archived: reformatting it would make every capture taken before differ
    # from every one after, on every rule it touched, and a capture whose
    # bundle Steam has overwritten cannot be re-derived to undo it.
    path = newest_export() / "logic" / "_rules.json"
    before = path.read_bytes()
    rules = json.loads(before.decode("utf-8"))
    for rule in rules.values():
        marked(rule["formula"], rule["formula"])
        wrap(rule["formula"])
    assert path.read_bytes() == before


def test_the_inserted_factor_is_the_only_text_marked() -> None:
    # The acceptance case, in miniature. `KillPerKill` gained one factor in
    # each branch of a ternary that repeats the whole product, and the
    # character diff answered with two fragments that are not expressions.
    factors = [
        "* (1 + Companions(14 = Rift Jocund))",
        "* (1 + Comp(168 = Crystal Glunko))",
        '* (1 + EtcBonus("96") / 100)',
    ]
    inserted = '* (1 + RoyalG("StatueBon", 2, 0) / 100)'
    before = "return max(1, Mainframe(4)) " + " ".join(factors)
    after = f"return max(1, Mainframe(4)) {factors[0]} {inserted} " + " ".join(factors[1:])
    changed = [
        span for row in marked(before, after) for span in row.spans if span.changed
    ]
    # One span, not one line. The marks are on the text now, so the answer is
    # the factor itself rather than the line it happens to sit on.
    assert [span.state for span in changed] == ["added"]
    assert changed[0].text.strip() == inserted


def test_a_compiler_rename_marks_nothing_at_all() -> None:
    # `o` became `_` between 1.19 and 1.20 and the game did nothing. Decision
    # 150 masked these for the term matcher; this path was built afterwards and
    # marked four lines of `DamageDealed.Max` for it -- 11 of the 34 changed
    # lines across the nine rules shown whole on that pair.
    before = (
        "for o in range(floor(save.FoodSlotsOwned)):\n"
        '    if "Blank" != save.EquipmentOrder[2][o]:\n'
        "        cache.DNSM.DDoTmap = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][o])]"
    )
    after = before.replace("[o]", "[_]").replace("for o in", "for _ in")
    rows = marked(before, after)
    assert not [span for row in rows for span in row.spans if span.changed]


def test_a_real_change_on_a_renamed_line_is_still_shown() -> None:
    # Masking must not swallow the line it happens to sit on: the temporary is
    # blanked for the match, and the rest of the line still has to differ for
    # the line to compare equal.
    before = "cache.DNSM.X = 10 * n.__cast(save.PixelHelperActor[26], pb)._GenINFO[107]"
    after = "cache.DNSM.X = 20 * n.__cast(save.PixelHelperActor[26], qb)._GenINFO[107]"
    # One row, and the two real differences marked inside it. The old gutter
    # answered "the whole line went and another came"; the reader wanted the
    # `10` and had to find it themselves.
    (row,) = marked(before, after)
    assert [(span.state, span.text) for span in row.spans if span.changed] == [
        ("changed", "20"),
        ("changed", "qb"),
    ]


def test_a_line_shown_as_unchanged_is_the_new_builds_own_text() -> None:
    # Two builds spell one temporary differently and the line is unchanged, so
    # only one of the two spellings can be printed. The new one is the version a
    # reader can look up against the bundle on their disk.
    before = "return max(1, o) * (1 + StampBonus('a') / 100)"
    after = "return max(1, _) * (1 + StampBonus('a') / 100)"
    (row,) = marked(before, after)
    assert [span.state for span in row.spans] == [SAME]
    assert "max(1, _)" in row.text


def _bare(text: str) -> list[str]:
    """Every token but the brackets, which is what the deep pass may drop."""
    return [one for one in _tokens(text) if one not in "()"]


class TestGoingDeeper:
    """`deep` breaks inside a line, and only where a rule is shown whole."""

    def test_a_right_nested_sum_becomes_one_bonus_per_line(self) -> None:
        # `ResearchStuff.ResearchEXPmulti` chains 21 bonuses onto one 950
        # character line. There is nothing at the top level to break at -- the
        # chain never returns to depth zero -- but inside the brackets it does.
        line = "return (1 + (Talent(1, 9) + (Companions(4) + save.Thing)))"
        assert wrap(line, deep=True).splitlines() == [
            "return (",
            "    1",
            "    + Talent(1, 9)",
            "    + Companions(4)",
            "    + save.Thing",
            ")",
        ]

    def test_a_chain_of_branches_becomes_one_branch_per_line(self) -> None:
        line = "return if Fn(51) >= 1 then 1000 else if Fn(41) >= 1 then 100 else 1"
        assert wrap(line, deep=True).splitlines() == [
            "return if Fn(51) >= 1 then 1000",
            "    else if Fn(41) >= 1 then 100 else 1",
        ]

    def test_a_bracket_that_opens_on_a_line_closes_on_a_line(self) -> None:
        # `max(` used to open on the same line as its first argument and close
        # three lines down glued to something else, so nothing on the page said
        # which bracket closed where. 55 lines across the archive were that.
        line = (
            "return max(1, (1 + Comp(4)) * (1 + Talent(1, 9) / 100)"
            " * (1 + save.A[2] / 100))"
        )
        shown = wrap(line, deep=True).splitlines()
        assert shown[0] == "return max("
        assert shown[-1] == ")"
        assert all(one.startswith("    ") for one in shown[1:-1])

    def test_it_is_off_unless_asked_for(self) -> None:
        # Blanket recursion makes the two sides split differently. This is a
        # display step for the block a reader is
        # shown, never the thing the line pairing matches on.
        line = "return (1 + (Talent(1, 9) + (Companions(4) + save.Thing)))"
        assert wrap(line) == line

    def test_a_line_holding_one_read_is_left_alone(self) -> None:
        line = "return (1 + (save.Thing + 2) / 100)"
        assert wrap(line, deep=True) == line

    def test_a_flattened_sum_keeps_the_bracket_the_divisor_divides(self) -> None:
        # `1 + (A + B + ...) / 100` is not `1 + A + B + ... / 100`. Dropping the
        # sum's own bracket along with the nesting would be a different number.
        line = "return (1 + (Talent(1, 9) + (Companions(4) + (save.A + save.B))) / 100)"
        assert wrap(line, deep=True).splitlines() == [
            "return (",
            "    1",
            "    + (",
            "        Talent(1, 9)",
            "        + Companions(4)",
            "        + save.A",
            "        + save.B",
            "    ) / 100",
            ")",
        ]

    def test_going_deeper_keeps_every_token_the_build_wrote_in_order(
        self, newest_export: Callable[[], Path]
    ) -> None:
        # The deep pass drops the compiler's associativity brackets and nothing
        # else, so the word-for-word rebuild the shallow pass promises becomes
        # this: the tokens are the build's own, in order, and only a `(` or `)`
        # can go. Asserted over every rule of the installed build.
        rules = json.loads(
            (newest_export() / "logic" / "_rules.json").read_text(encoding="utf-8")
        )
        for rule in rules.values():
            for line in rule["formula"].splitlines():
                shown = wrap(line, deep=True)
                assert _bare(shown) == _bare(line)
                assert shown.count("(") <= line.count("(")
                assert shown.count(")") <= line.count(")")


def test_a_product_splits_when_one_factor_holds_both_reads() -> None:
    # `cache.X *= i * pow(...) * (1 + (save.A[t] - 1) * CustomLists.B[t][2] / 100)`
    # has three factors and only one of them reads, so the product never split
    # and its two reads stayed on one 150-character line. Only where a rule is
    # shown whole: the pairing wants both sides to break the same way.
    line = (
        "cache.DNSM.X *= i * pow(1.2, i)"
        " * (1 + (save.A[t] - 1) * CustomLists.B[t][2] / 100)"
    )
    assert wrap(line) == line
    assert len(wrap(line, deep=True).splitlines()) > 1
    for shown in wrap(line, deep=True).splitlines():
        assert _reads_of(shown) <= 1


def _reads_of(text: str) -> int:
    from idleonwikibot.core.logic.layout import CALL, LANGUAGE, MATHS, READ, _body

    body = text[_body(text) :]
    return len(READ.findall(body)) + sum(
        1 for name in CALL.findall(body) if name not in MATHS and name not in LANGUAGE
    )


def test_a_laid_out_rule_is_the_same_expression_the_build_wrote(newest_export: Callable[[], Path]) -> None:
    # The property that matters more than any shape: the layout may move a rule
    # onto forty lines and drop the compiler's associativity, and it may not
    # change what the rule says. Compared as values -- sums flattened carrying
    # the signs their addends actually have -- so a bracket that mattered, such
    # as the one a divisor divides, shows up as a difference.
    rules = json.loads(
        (newest_export() / "logic" / "_rules.json").read_text(encoding="utf-8")
    )
    compared = 0
    for rule in rules.values():
        formula = rule["formula"].removeprefix("return ").strip()
        if "\n" in formula:
            continue
        shown = " ".join(wrap(formula, deep=True, width=88).split())
        before, after = fragment_parser.parse(formula), fragment_parser.parse(shown)
        if before is None or after is None:
            continue
        compared += 1
        assert _valued(before[1]) == _valued(after[1]), rule["formula"][:80]
    assert compared > 500, "the corpus should offer hundreds of single expressions"


def _valued(node: fragment_nodes.Node) -> object:
    """One node as a tuple, with its `+` chains flattened in the order written."""
    if isinstance(node, fragment_nodes.Binary) and node.operator in ("+", "-"):
        return ("sum", tuple(
            (sign, _valued(part)) for sign, part in reading._signed(node, "+")
        ))
    if isinstance(node, fragment_nodes.Binary):
        return ("op", node.operator, _valued(node.left), _valued(node.right))
    if isinstance(node, fragment_nodes.Branch):
        # The condition is text on the node, so it is compared with its
        # whitespace collapsed: an indent is not part of an expression.
        return ("branch", " ".join(node.condition.split()), _valued(node.body))
    if isinstance(node, fragment_nodes.Negated):
        return ("neg", _valued(node.inner))
    if isinstance(node, fragment_nodes.Call):
        return ("call", node.name, tuple(_valued(one) for one in node.args))
    if isinstance(node, fragment_nodes.Reference):
        return ("ref", node.name, node.args, node.subscript)
    if isinstance(node, fragment_nodes.Number | fragment_nodes.Literal):
        return ("value", node.text)
    raise AssertionError(f"no shape for {node!r}")


def test_a_calls_arguments_break_at_the_comma() -> None:
    # `max(1, min(2, Comp(143)) + CompLV2(143))` put `1,` on the same line as
    # the second argument's first term, so where the `+` attached took a second
    # read. Verified against the bundle on `Minehead.CurrencyGain`.
    line = "return max(1, min(2, Companions(143)) + CompLV2(143)) * save.A[1]"
    shown = wrap(line, deep=True).splitlines()
    assert "1," in [one.strip() for one in shown]


class TestAnApostropheInTheGamesOwnProse:
    """An annotation carries the game's text, and some of it has an apostrophe.

    `AchieveStatus(235 = Zero G Scorin')` has exactly one. Read as an opening
    quote it swallowed the rest of the line: every bracket after it went
    uncounted, no top-level operator could be found, and
    `ArbitraryCode.MonsterCash` fell back to a width-only fold at **992
    characters** -- `SkillStats.AllSkillxpz` at 844 for the same reason. Both
    are 86 now.

    The rewriter writes every string literal with a double quote, so that is
    the only thing that opens one.
    """

    def test_a_sum_still_flattens_past_an_apostrophe(self) -> None:
        text = (
            "return 1 + (A(1 = Alpha) + (B(2 = Zero G Scorin') "
            "+ (C(3 = Gamma) + D(4 = Delta))))"
        )
        out = wrap(text, deep=True, width=96)
        assert "    + C(3 = Gamma)" in out
        assert max(len(line) for line in out.split(chr(10))) < 40

    def test_a_double_quoted_string_still_hides_its_brackets(self) -> None:
        # A bracket inside a real string literal is text, not structure, and
        # counting it would put the whole line at the wrong depth.
        out = wrap('return A("a)b") * B(2) * C(3)', deep=True, width=20)
        assert '"a)b"' in out
        assert "* B(2)" in out
        assert "* C(3)" in out


class TestATernaryValueBreaksAtItsOwnJoins:
    """A long line is split into readable chunks.

    A ternary written as a value has three parts and the condition is the one
    that grows. `RunCodeOfType.AllowUI` asks fourteen questions before its
    `then`, and with only `else` to break at they all stayed on one line of
    **728 characters**.

    A block header is a different case and is left to `_header`, which is
    careful never to put the `:` away from its `if`. A condition inside a value
    has no `:` to strand.
    """

    def test_the_three_parts_get_their_own_lines(self) -> None:
        out = wrap(
            "return if save.A == 1 then save.B[0] else save.C[0]",
            deep=True,
            width=20,
        )
        lines = [line.strip() for line in out.split(chr(10))]
        assert any(line.startswith("then ") for line in lines)
        assert any(line.startswith("else ") for line in lines)

    def test_a_long_condition_breaks_at_its_questions(self) -> None:
        out = wrap(
            "return if save.A == 1 or save.B == 2 or save.C == 3 then 1 else 0",
            deep=True,
            width=30,
        )
        assert out.count(" or ") == 2
        # Each question on its own line: no line carries two of them.
        assert all(line.count(" or ") <= 1 for line in out.split(chr(10)))
        assert len(out.split(chr(10))) >= 3

    def test_a_block_header_still_keeps_its_colon(self) -> None:
        # The rule `_header` exists for: 60 rules once had the `:` three lines
        # below the `if`.
        out = wrap(
            "if save.A == 1 and save.B == 2 and save.C == 3:", deep=True, width=20
        )
        assert out.rstrip().endswith(":")


def test_a_span_note_is_never_wrapped_onto_a_line_of_its_own() -> None:
    # The note is written with `spans.COMMENT`, one space before the `#`.
    # Looking for two spaces here found nothing at all, so five span notes
    # wrapped and left `- 1]` sitting under the loop as though it were code.
    line = (
        "    for index in range(len(CustomLists.ArcaneUpg)):"
        " # walks save.Arcane[0..len(CustomLists.ArcaneUpg) - 1]"
    )
    assert wrap(line, width=88) == line
