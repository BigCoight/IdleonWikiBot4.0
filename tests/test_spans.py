"""Tests for saying which save slots a loop's indexed read walks over.

Most of these are refusals. Seven tenths of what looks like a loop variable in
this corpus is the rule's own input -- `save.Ninja[floor(t)]` is one slot chosen
by the caller's argument -- and a span there would be a confident wrong claim
about what the rule reads. So the tests that matter are the ones saying what is
left exactly as it was.
"""

from __future__ import annotations

from idleonwikibot.logic.simplify import simplify_counted


def spanned(text: str) -> str:
    return simplify_counted(text)[0]


def loop(body: str, bound: str = "4", variable: str = "s") -> str:
    return f"for {variable} in range({bound}):\n    {body}"


class TestASpanTheTreeProves:
    def test_an_offset_index_names_the_slots_it_walks(self) -> None:
        # The brief's own worked example, and the maintainer's chosen form:
        # the bound is substituted inline, with no footnote to look up.
        assert spanned(loop("save.TowerInfo[9 + s] = 1", "9")) == (
            "for s in range(9):\n    save.TowerInfo[9..17] = 1"
        )

    def test_a_bare_index_starts_at_zero(self) -> None:
        assert "save.X[0..3]" in spanned(loop("save.X[s] = 1"))

    def test_a_rounding_call_around_the_variable_is_the_variable(self) -> None:
        # A loop counter is an integer, so `floor(s)` is `s`. The compiler
        # writes one round on nearly every subscript.
        assert "save.X[0..3]" in spanned(loop("save.X[floor(s)] = 1"))

    def test_an_expression_bound_keeps_its_expression(self) -> None:
        # A bound that is itself a read is more use than the letter, even
        # without a number: `save.Arcane[0..len(CustomLists.ArcaneUpg) - 1]`
        # says one slot per upgrade.
        assert "save.Arcane[0..len(CustomLists.ArcaneUpg) - 1]" in spanned(
            loop("save.Arcane[s] = 1", "len(CustomLists.ArcaneUpg)")
        )

    def test_the_span_is_never_one_slot_wider_than_the_loop(self) -> None:
        # `range(N)` is `0..N-1`. Off by one here would be a claim about a slot
        # the rule never touches, printed as though the rule touched it.
        assert "save.X[0..0]" in spanned(loop("save.X[s] = 1", "1"))
        assert "save.X[5..5]" in spanned(loop("save.X[5 + s] = 1", "1"))


class TestWhatIsLeftAsItWas:
    def test_the_rules_own_input_is_not_a_loop_variable(self) -> None:
        # 504 of the 698 loop-variable-shaped subscripts in the corpus. The
        # caller chose the slot; there is no range.
        text = loop("save.Ninja[floor(t)] = 1")
        assert "save.Ninja[floor(t)]" in spanned(text)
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
        text = "for s in range(4):\n    save.X[s] = 1\n    s = save.Y[0] + 1"
        assert "save.X[s]" in spanned(text)
        assert simplify_counted(text)[1].reassigned == 1

    def test_a_multiplied_index_is_not_a_span(self) -> None:
        # `save.X[2 * s]` walks every other slot. `0..6` would be a lie about
        # four of the seven it names.
        text = loop("save.X[2 * s] = 1")
        assert "save.X[2 * s]" in spanned(text)
        assert simplify_counted(text)[1].not_a_span == 1

    def test_a_countdown_index_is_not_a_span(self) -> None:
        # `9 - s` runs the other way, so the span would have to be written the
        # other way round. Rare enough to refuse rather than reason about.
        assert "save.X[9 - s]" in spanned(loop("save.X[9 - s] = 1"))

    def test_a_span_covering_its_own_container_is_not_written(self) -> None:
        # `save.AnvilPA[0..len(save.AnvilPA) - 1]` says exactly what the `for`
        # header said one line above, at five times the width. 40 of the
        # corpus's 65 provable spans are this shape.
        text = loop("save.AnvilPA[s] = 1", "len(save.AnvilPA)")
        assert "save.AnvilPA[s]" in spanned(text)
        assert simplify_counted(text)[1].whole_container == 1

    def test_a_shipped_table_is_not_a_save_slot(self) -> None:
        # The atlas is about the player's save. A shipped table's rows are
        # named by a different route entirely.
        # Assigned into a save path rather than a temporary, or the de-alias
        # pass claims the line before this one ever sees it.
        assert "CustomLists.Owlz[s]" in spanned(loop("save.Z = CustomLists.Owlz[s]"))


class TestTheCounts:
    def test_a_rule_with_no_indexed_read_counts_nothing(self) -> None:
        assert simplify_counted("return 1 + 2")[1].written == 0

    def test_every_span_written_is_counted(self) -> None:
        found = simplify_counted(loop("save.X[s] = save.Y[1 + s]"))[1]
        assert found.written == 2
