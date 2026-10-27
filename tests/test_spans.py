"""Tests for saying which save slots a loop's indexed read walks over.

Most of these are refusals. Seven tenths of what looks like a loop variable in
this corpus is the rule's own input -- `save.Ninja[floor(t)]` is one slot chosen
by the caller's argument -- and a span there would be a confident wrong claim
about what the rule reads. So the tests that matter are the ones saying what is
left exactly as it was.
"""

from __future__ import annotations

from idleonwikibot.core.logic.simplify import simplify_counted


def spanned(text: str) -> str:
    return simplify_counted(text)[0]


def loop(body: str, bound: str = "4", variable: str = "s") -> str:
    return f"for {variable} in range({bound}):\n    {body}"


class TestASpanTheTreeProves:
    """The span goes on the loop, not on the read.

    At one iteration `save.TowerInfo[9 + s]` reads **one** slot; the loop as a
    whole reads nine. Writing the span on the read said the rule read all nine
    every time round, which is more informative and false. The read is now left
    exactly as it was and the span is stated once, on the header it is true of.
    """

    def test_an_offset_index_notes_the_slots_the_loop_walks(self) -> None:
        assert spanned(loop("save.TowerInfo[9 + s] = 1", "9")) == (
            "for index in range(9): # walks save.TowerInfo[9..17]\n"
            "    save.TowerInfo[9 + index] = 1"
        )

    def test_the_read_itself_is_untouched(self) -> None:
        # The half that was wrong. A line inside the loop says what that
        # iteration does, and nothing else.
        body = spanned(loop("save.X[s] = 1")).split("\n")[1]
        assert body.strip() == "save.X[index] = 1"

    def test_a_bare_index_starts_at_zero(self) -> None:
        assert "# walks save.X[0..3]" in spanned(loop("save.X[s] = 1"))

    def test_a_rounding_call_around_the_variable_is_the_variable(self) -> None:
        # A loop counter is an integer, so `floor(s)` is `s`. The compiler
        # writes one round on nearly every subscript.
        assert "# walks save.X[0..3]" in spanned(loop("save.X[floor(s)] = 1"))

    def test_two_reads_of_the_same_slots_are_one_fact_about_the_loop(self) -> None:
        assert spanned(loop("save.X[s] = save.X[s] + 1")).count("save.X[0..3]") == 1

    def test_a_read_on_the_outer_variable_is_noted_on_the_outer_loop(self) -> None:
        # The span belongs to the loop that declares the variable, not to
        # whichever loop the read happens to sit in.
        text = (
            "for s in range(4):\n"
            "    for i in range(3):\n"
            "        save.X[s] = save.Y[i]\n"
        )
        outer, inner = spanned(text).split("\n")[:2]
        assert outer == "for index in range(4): # walks save.X[0..3]"
        assert inner.strip() == "for index2 in range(3): # walks save.Y[0..2]"

    def test_an_expression_bound_keeps_its_expression(self) -> None:
        # A bound that is itself a read is more use than the letter, even
        # without a number: `save.Arcane[0..len(CustomLists.ArcaneUpg) - 1]`
        # says one slot per upgrade.
        assert "# walks save.Arcane[0..len(CustomLists.ArcaneUpg) - 1]" in spanned(
            loop("save.Arcane[s] = 1", "len(CustomLists.ArcaneUpg)")
        )

    def test_the_span_is_never_one_slot_wider_than_the_loop(self) -> None:
        # `range(N)` is `0..N-1`. Off by one here would be a claim about a slot
        # the rule never touches, printed as though the rule touched it.
        assert "# walks save.X[0..0]" in spanned(loop("save.X[s] = 1", "1"))
        assert "# walks save.X[5..5]" in spanned(loop("save.X[5 + s] = 1", "1"))


class TestWhatIsLeftAsItWas:
    def test_the_rules_own_input_is_not_a_loop_variable(self) -> None:
        # 504 of the 698 loop-variable-shaped subscripts in the corpus. The
        # caller chose the slot; there is no range.
        text = loop("save.Ninja[floor(t)] = 1")
        assert "#" not in spanned(text)
        assert simplify_counted(text)[1].not_a_loop_variable == 1

    def test_a_variable_outside_every_loop_is_left_alone(self) -> None:
        assert spanned("save.Ninja[floor(t)] = 1") == "save.Ninja[floor(t)] = 1"

    def test_an_unconverted_loop_says_nothing_about_its_variable(self) -> None:
        # A `for (…)` the range idiom could not read is exactly the case where
        # nobody knows the range, so nothing inside it is spanned.
        text = "for (s < 4):\n    save.X[s] = 1\n    o = s++"
        assert "save.X[s]" in spanned(text)

    def test_a_loop_that_reassigns_its_own_variable_spans_nothing(self) -> None:
        # The span it looks like it walks is not the span it walks.
        # The reassignment sits after the read so the adjacent collapse, which
        # runs first, does not fold the seven in and answer a different question.
        #
        # The counter keeps its letter here for the same reason it gets no
        # span: the body writes it, so `index` would be a promise about what
        # the name holds that the next line breaks.
        text = "for s in range(4):\n    save.X[s] = 1\n    s = save.Y[0] + 1"
        assert "save.X[s]" in spanned(text)
        assert simplify_counted(text)[1].reassigned == 1

    def test_a_multiplied_index_is_not_a_span(self) -> None:
        # `save.X[2 * s]` walks every other slot. `0..6` would be a lie about
        # four of the seven it names.
        text = loop("save.X[2 * s] = 1")
        assert "#" not in spanned(text)
        assert simplify_counted(text)[1].not_a_span == 1

    def test_a_countdown_index_is_not_a_span(self) -> None:
        # `9 - s` runs the other way, so the span would have to be written the
        # other way round. Rare enough to refuse rather than reason about.
        assert "#" not in spanned(loop("save.X[9 - s] = 1"))

    def test_a_span_covering_its_own_container_is_not_written(self) -> None:
        # `save.AnvilPA[0..len(save.AnvilPA) - 1]` says exactly what the `for`
        # header said one line above, at five times the width. 40 of the
        # corpus's 65 provable spans are this shape.
        text = loop("save.AnvilPA[s] = 1", "len(save.AnvilPA)")
        assert "#" not in spanned(text)
        assert simplify_counted(text)[1].whole_container == 1

    def test_a_shipped_table_is_not_a_save_slot(self) -> None:
        # The atlas is about the player's save. A shipped table's rows are
        # named by a different route entirely.
        # Assigned into a save path rather than a temporary, or the de-alias
        # pass claims the line before this one ever sees it.
        assert "#" not in spanned(loop("save.Z = CustomLists.Owlz[s]"))


class TestTheCounts:
    def test_a_rule_with_no_indexed_read_counts_nothing(self) -> None:
        assert simplify_counted("return 1 + 2")[1].written == 0

    def test_every_span_written_is_counted(self) -> None:
        found = simplify_counted(loop("save.X[s] = save.Y[1 + s]"))[1]
        assert found.written == 2


class TestALoopThatCanStopEarly:
    """range(9) is how far a loop may go, not how far it goes.

    A guard welded into a loop condition becomes an if/break at the top of the
    body, which gives eight rules a real range where they had none. The span
    pass then reads that range as the slots the loop walks -- and a loop
    breaking at the first zero
    may never read seven of them. Same refusal as the loop that
    rewrites its own variable, and for the same reason.
    """

    def test_a_loop_that_breaks_spans_nothing(self) -> None:
        text = (
            "for index in range(9):\n"
            "    if save.X[index] < 0:\n"
            "        break\n"
            "    save.X[index] = 1"
        )
        assert "#" not in spanned(text)

    def test_a_break_in_a_nested_loop_belongs_to_that_loop(self) -> None:
        # It stops the inner loop, and says nothing about the outer one.
        text = (
            "for index in range(4):\n"
            "    save.X[index] = 1\n"
            "    for index2 in range(3):\n"
            "        break"
        )
        assert "# walks save.X[0..3]" in spanned(text)


class TestNamingTheGroup:
    """A span's name belongs to the run, and never leaks onto a slot inside it."""

    def test_a_span_and_the_slot_at_its_first_index_are_different_entries(self) -> None:
        # `FarmUpg[20..99]` is "Exotic Market levels" as a group. That says
        # nothing about what slot 20 holds on its own, so the two atlases are
        # kept apart and neither can answer for the other.
        from idleonwikibot.repos._core.overrides import _slot_path

        assert _slot_path({"span": [20, 99]}) == ((20,), 99)
        assert _slot_path({"index": 20}) == ((20,), None)

    def test_no_span_reaches_the_single_slot_atlas(self) -> None:
        from idleonwikibot.repos._core.overrides import save_indexes

        assert [entry.slot for entry in save_indexes().values() if entry.is_span] == []

    def test_every_recorded_span_is_one_bracket_deep(self) -> None:
        # A span is written onto a loop header, and a loop walks a range of one
        # dimension. A two-dimensional span would be a claim about a shape that
        # does not occur in the corpus.
        from idleonwikibot.repos._core.overrides import save_spans

        assert all(len(entry.path) == 1 for entry in save_spans().values())


class TestFindingASpanThatHasBeenNamed:
    """The pattern that finds a span has to survive the annotation it causes."""

    def test_a_named_span_is_still_found_by_the_pattern(self) -> None:
        # The failure this pins: once a confirmed span is annotated the header
        # reads `save.FarmUpg[20..99 = Exotic Market levels]`, and a pattern
        # ending at the digits stops matching it. Every *answered* span then
        # disappeared from `naming`, which reported them as unreachable -- the
        # subject looking worse the more of it had been settled.
        from idleonwikibot.core.naming.subjects.spans import _SPAN

        bare = _SPAN.search("# walks save.FarmUpg[20..99]")
        named = _SPAN.search("# walks save.FarmUpg[20..99 = Exotic Market levels]")
        marked = _SPAN.search("# walks save.Dream[2..15 ?Equinox upgrade levels]")

        assert bare is not None and named is not None and marked is not None
        assert bare.groups() == ("FarmUpg", "20", "99")
        assert named.groups() == ("FarmUpg", "20", "99")
        assert marked.groups() == ("Dream", "2", "15")

    def test_the_question_lists_pattern_agrees_with_the_naming_one(self) -> None:
        # Two copies of one pattern in two modules is a thing that drifts, and
        # the drift is silent: the report would ask about a span the naming
        # table calls answered.
        from idleonwikibot.core.naming.subjects.spans import _SPAN
        from idleonwikibot.core.tools.reports.question_finders import _SPAN_NOTE

        assert _SPAN.pattern == _SPAN_NOTE.pattern
