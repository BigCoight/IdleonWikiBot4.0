"""The marked rule a changelog page prints, now that it is also highlighted.

Every test here is about the same thing: **colour is an extra and the marking
is the content.** Anything that makes the highlighting a condition of the
marking landing is a defect, not a trade.
"""

from __future__ import annotations

import re

import pytest

from idleonwikibot.core.diff.changelog_render import _marked_rule
from idleonwikibot.core.diff.whole import (
    ADDED,
    CHANGED,
    REMOVED,
    SAME,
    MarkedRow,
    MarkedSpan,
)

_STYLE = re.compile(r'\sstyle="[^"]*"')
_SPAN = re.compile(r"</?span>")


def stripped(html: str) -> str:
    """What GitHub renders, and what a reader with no colour sees."""
    return _SPAN.sub("", _STYLE.sub("", html))


def rows(*spans: tuple[str, str]) -> tuple[MarkedRow, ...]:
    return (MarkedRow(tuple(MarkedSpan(state, text) for state, text in spans)),)


ALL_THREE = (
    MarkedRow(
        (
            MarkedSpan(SAME, "return save.Rift[0] < "),
            MarkedSpan(CHANGED, "25"),
            MarkedSpan(SAME, " and "),
            MarkedSpan(REMOVED, "n.__cast("),
            MarkedSpan(ADDED, "floor("),
            MarkedSpan(SAME, "cache.DNSM.X)"),
        )
    ),
)


class TestTheMarkingSurvives:
    def test_all_three_states_are_still_there_with_no_colour_at_all(self) -> None:
        out = stripped("\n".join(_marked_rule(ALL_THREE)))
        assert "<b>floor(</b>" in out
        assert "<s>n.__cast(</s>" in out
        assert "<i>25</i>" in out

    @pytest.mark.parametrize("colour", [False, True])
    def test_stripping_the_colour_leaves_the_rules_own_text(self, colour: bool) -> None:
        # The highlighting adds spans and nothing else. If a span ever carried
        # a character of its own, this is where it would show up.
        out = stripped("\n".join(_marked_rule(ALL_THREE)))
        body = out.split("<pre>\n")[1].split("\n</pre>")[0]
        marks = re.sub(r"</?[bsi]>", "", body).replace("&lt;", "<")
        assert marks == "return save.Rift[0] < 25 and n.__cast(floor(cache.DNSM.X)"

    def test_the_emphasis_never_covers_the_indent(self) -> None:
        # A bold run starting with eight spaces draws a bar across the indent,
        # and the indent is the rule's shape rather than part of the change.
        out = "\n".join(_marked_rule(rows((ADDED, "        x = 1"))))
        assert "<b>        " not in stripped(out)


class TestTheThreeDevices:
    def test_a_line_that_changed_gets_a_coloured_gutter(self) -> None:
        out = "\n".join(_marked_rule(rows((ADDED, "x = 1")), colour=True))
        assert "border-left:3px solid #2da44e" in out

    def test_a_line_that_did_not_keeps_the_gutters_width(self) -> None:
        # Without it the unchanged lines sit six pixels to the left of the
        # changed ones and the whole block looks ragged.
        out = "\n".join(_marked_rule(rows((SAME, "x = 1")), colour=True))
        assert "border-left:3px solid transparent" in out

    def test_a_marked_run_gets_a_wash_behind_it(self) -> None:
        out = "\n".join(_marked_rule(rows((CHANGED, "25")), colour=True))
        assert "background:rgba(207,34,46,0.13)" in out

    def test_everything_unmarked_steps_back_even_on_an_unchanged_line(self) -> None:
        # The block exists because the rule changed, so every line of it that
        # did not is context. Muting only the changed lines' neighbours is
        # what left bold competing with the colour.
        out = "\n".join(_marked_rule(rows((SAME, "return cache.DNSM.X")), colour=True))
        assert "opacity:0.55" in out

    def test_a_marked_run_does_not_step_back(self) -> None:
        marked_only = "\n".join(_marked_rule(rows((ADDED, "cache.DNSM.X")), colour=True))
        body = marked_only.split("<b>")[1].split("</b>")[0]
        assert "opacity" not in body

    def test_the_wash_does_not_repaint_the_games_own_names(self) -> None:
        # `t` and `i` are the game's parameter slots and have no kind. Painting
        # them the mark's colour would say they were one.
        out = "\n".join(_marked_rule(rows((ADDED, "floor(t)")), colour=True))
        assert "background:rgba(45,164,78,0.13)" in out
        assert "color:#2da44e" not in out


class TestHighlightingInsideAMark:
    def test_a_changed_run_still_says_what_it_is_made_of(self) -> None:
        out = "\n".join(_marked_rule(rows((ADDED, "cache.DNSM.X")), colour=True))
        assert "<b>" in out and "color:#1f8a5f" in out

    def test_a_mark_that_cuts_a_token_in_half_keeps_the_tokens_kind(self) -> None:
        # The line is classified whole and then divided at the marks. Split
        # first, `cache.DNS` and `M.X` are two names this would call nothing.
        out = "\n".join(
            _marked_rule(rows((SAME, "cache.DNS"), (CHANGED, "M.X + 1")), colour=True)
        )
        assert out.count("color:#1f8a5f") == 2

    def test_an_elided_run_is_still_a_count_and_not_a_line(self) -> None:
        out = "\n".join(_marked_rule((MarkedRow(elided=9),)))
        assert "… 9 unchanged lines" in out
