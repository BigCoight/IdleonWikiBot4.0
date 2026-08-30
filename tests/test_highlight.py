"""Tests for the one classifier every surface's colour comes from."""

from __future__ import annotations

import pytest

from idleonwikibot.core.logic.highlight import (
    Kind,
    Piece,
    classify,
    cut,
    to_ansi,
    to_app,
    to_document,
)


def kinds(line: str) -> list[tuple[str, str]]:
    return [(p.kind.value, p.text) for p in classify(line)]


def kind_of(line: str, text: str) -> Kind:
    """The kind of the piece holding exactly ``text``.

    Compared with the surrounding space stripped: a run this module named
    nothing is merged with the whitespace around it, so a bare `t` arrives as
    the piece `"t "`.
    """
    for piece in classify(line):
        if piece.text.strip() == text:
            return piece.kind
    raise AssertionError(f"no piece is {text!r} in {kinds(line)}")


class TestNothingIsLost:
    """The first thing a highlighter has to do is not edit the code."""

    @pytest.mark.parametrize(
        "line",
        [
            "",
            "   ",
            "return 1",
            "if save.AnvilPAselect[index] != -1 and floor(x) > 50:",
            'x = "GODSHARD_SET" + str(save.UserInfo[0])',
            "for s in range(9):    # walks save.TowerInfo[9..17]",
            "return if t >= 70 then round(0.6) else 1",
            "return Talent(1, 71 = Dungeon XP) * save.DummyList[134 ?Days since]",
        ],
    )
    def test_the_pieces_are_the_line(self, line: str) -> None:
        # Every renderer concatenates the pieces back. A classifier that drops
        # a space or a bracket edits the game's own text, which is the one
        # thing the whole rewrite promises not to do.
        assert "".join(p.text for p in classify(line)) == line

    def test_neighbouring_pieces_never_share_a_kind(self) -> None:
        found = classify("floor(save.X[0]) + floor(save.Y[1])")
        assert all(a.kind != b.kind for a, b in zip(found, found[1:], strict=False))


class TestTheProjectsOwnWords:
    def test_then_is_ours_and_not_a_keyword(self) -> None:
        # Decision 62 keeps the inline ternary, so `then` is on 394 lines and
        # is not Python. A Python lexer is the thing that cannot colour it.
        assert kind_of("return if a then b else c", "then") is Kind.OURS

    def test_is_not_set_is_one_phrase(self) -> None:
        # Decision 65's cache-miss probe is a single question. Split into
        # keyword, keyword and verb it reads as three things happening.
        assert ("ours", "is not set") in kinds("if cache.DNSM.X is not set:")

    def test_is_set_is_the_same_phrase(self) -> None:
        assert ("ours", "is set") in kinds("if cache.DNSM.X is set:")


class TestTheThreeDataRoots:
    def test_save_cache_and_a_table_are_three_kinds(self) -> None:
        # One kind for all three would put the player's state, the developer's
        # scratch and the game's shipped tables in one bucket, which is what
        # decision 65 was written to stop.
        line = "save.A[0] + cache.DNSM.B + CustomLists.C[1]"
        assert kind_of(line, "save.A") is Kind.SAVE
        assert kind_of(line, "cache.DNSM.B") is Kind.CACHE
        assert kind_of(line, "CustomLists.C") is Kind.TABLE

    def test_a_root_with_no_path_after_it_is_not_a_read(self) -> None:
        assert kind_of("save = 1", "save") is Kind.PLAIN

    def test_the_prefix_is_what_tells_them_apart_without_colour(self) -> None:
        # Nothing may depend on hue alone. Each root spells itself out, so
        # stripping every span still leaves three distinguishable things.
        for text, root in (("save.A[0]", "save."), ("cache.X.B", "cache.")):
            assert to_document(classify(text)).count(root.rstrip(".")) >= 1


class TestNamesThisProjectInvented:
    @pytest.mark.parametrize(
        "name", ["index", "index2", "temp", "temp3", "PlayerDATABASE_entry", "NjEQ_entry2"]
    )
    def test_a_name_we_made_up_is_its_own_kind(self, name: str) -> None:
        assert kind_of(f"{name} + 1", name) is Kind.INVENTED

    @pytest.mark.parametrize("name", ["t", "i", "s", "indexed", "temperature"])
    def test_the_games_own_names_are_not(self, name: str) -> None:
        # `i` and `s` are the game's parameter slots. Colouring them as ours
        # would claim we named them, which is the opposite of true.
        assert kind_of(f"{name} + 1", name) is not Kind.INVENTED


class TestAnnotations:
    def test_a_confirmed_slot_splits_into_number_marker_and_name(self) -> None:
        line = "save.Talent[71 = Dungeon XP]"
        assert kind_of(line, "71") is Kind.NUMBER
        assert kind_of(line, "=") is Kind.MARKER
        assert kind_of(line, "Dungeon XP") is Kind.ANNOTATION

    def test_a_proposal_keeps_its_question_mark_as_its_own_kind(self) -> None:
        # The `?` is the entire marking that says nobody has agreed to this
        # name. Folding it into the name would say the opposite.
        line = "save.OptionsListAccount[134 ?Days since]"
        assert kind_of(line, "?") is Kind.MARKER
        assert kind_of(line, "Days since") is Kind.PROPOSAL

    def test_a_confirmed_name_and_a_proposed_one_are_not_one_kind(self) -> None:
        # A confirmed name is the payoff of the whole annotation system and is
        # drawn to be read. A proposal is a note in the margin. Drawing both
        # the same way made the least certain thing in a read the loudest.
        assert kind_of("save.X[71 = Dungeon XP]", "Dungeon XP") is Kind.ANNOTATION
        assert kind_of("save.X[71 ?Dungeon XP]", "Dungeon XP") is Kind.PROPOSAL

    def test_a_proposal_is_drawn_like_a_note_and_not_like_a_fact(self) -> None:
        quiet = to_document(classify("save.X[0 ?Meal levels]"))
        assert "font-weight:600\">Meal levels" not in quiet
        assert "#6e7781\">Meal levels" in quiet

    def test_an_annotation_inside_a_call_is_found_too(self) -> None:
        # 270 of the 667 annotations open with `(` and 76 with `,`. Matching
        # only `[` would leave more than half of them uncoloured.
        assert kind_of("Talent(1, 26 = CMON OUT CRYSTALS)", "=") is Kind.MARKER

    def test_a_plain_assignment_is_not_an_annotation(self) -> None:
        assert kind_of("save.Thing[0] = 5", "=") is Kind.OPERATOR

    def test_a_proposed_input_name_is_marked_the_same_way(self) -> None:
        line = "str(save.GetPlayersUsernames[floor(?player)])"
        assert kind_of(line, "?") is Kind.MARKER
        assert kind_of(line, "player") is Kind.PROPOSAL


class TestSpans:
    def test_a_resolved_span_is_one_piece(self) -> None:
        # `9..17` lexed as four tokens reads as two numbers and two dots, and
        # a retuned span then reports as three separate edits rather than one.
        assert kind_of("save.TowerInfo[9..17]", "9..17") is Kind.SPAN

    def test_a_note_the_renderer_added_is_one_piece_to_its_end(self) -> None:
        # Decision 29 reserved `#`, and the maintainer settled that a comment
        # is one colour throughout -- its inner span included.
        line = "for s in range(9):    # walks save.TowerInfo[9..17]"
        assert ("comment", "# walks save.TowerInfo[9..17]") in kinds(line)


class TestWhatItRefusesToName:
    def test_an_unknown_name_is_plain(self) -> None:
        # Decision 22 applied to a colour: a kind it cannot name is drawn as
        # nothing rather than guessed at.
        assert kind_of("ActorEvents_20 + _GenINFO[3]", "ActorEvents_20") is Kind.PLAIN

    def test_a_plain_piece_gets_no_markup(self) -> None:
        assert to_document([Piece(Kind.PLAIN, "t")]) == "t"
        assert to_app([Piece(Kind.PLAIN, "t")]) == "t"


class TestCuttingForTheChangelog:
    def test_a_run_that_splits_a_token_keeps_the_tokens_kind(self) -> None:
        # A changelog mark covers a slice of the line and does not respect a
        # token. Classifying each slice on its own would see `save.Bo` and
        # `ats` and call neither of them a read.
        pieces = classify("a + save.Boats[0]")
        left, right = cut(pieces, [8, 9])
        assert "".join(p.text for p in left) == "a + save"
        assert left[-1].kind is Kind.SAVE and right[0].kind is Kind.SAVE

    def test_runs_that_do_not_cover_the_line_are_refused(self) -> None:
        pieces = classify("abc")
        with pytest.raises(ValueError):
            cut(pieces, [2])
        with pytest.raises(ValueError):
            cut(pieces, [9])


class TestTheRenderers:
    """Three renderers, one set of kinds. They must agree about what exists."""

    def test_every_renderer_gives_back_the_same_text(self) -> None:
        import re

        line = 'if cache.X.Y is not set: return CustomLists.Z[54 = Name]'
        pieces = classify(line)
        assert re.sub(r"</?span[^>]*>", "", to_document(pieces)).replace(
            "&gt;", ">"
        ) == line
        assert re.sub(r"</?(span|a)[^>]*>", "", to_app(pieces)) == line
        assert re.sub(r"\x1b\[[\d;]*m", "", to_ansi(pieces)) == line

    def test_the_app_links_a_table_read_it_has_a_destination_for(self) -> None:
        out = to_app(classify("CustomLists.RANDOlist[0]"), lambda s: f"/data?section={s}")
        assert 'href="/data?section=RANDOlist"' in out

    def test_a_section_with_no_destination_is_not_linked(self) -> None:
        # The eight sections no repository is built from. A dead link is worse
        # than none, so they render like any other read.
        out = to_app(classify("CustomLists.RandoMap[0]"), lambda s: None)
        assert "<a " not in out

    def test_only_a_table_read_is_ever_linked(self) -> None:
        out = to_app(classify("save.Boats[0] + cache.X.Y"), lambda s: "/anywhere")
        assert "<a " not in out
