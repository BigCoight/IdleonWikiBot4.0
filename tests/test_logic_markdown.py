"""Tests for the markdown rendering of deciphered logic."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from idleonwikibot.core.logic.layout import _fold
from idleonwikibot.core.logic.markdown import (
    anchor,
    function_page,
    index_page,
    rule_section,
)
from idleonwikibot.core.logic.report import Deciphered, Decipherer

KNOWN = {"ArbitraryCode": {"CrystalSpawn", "CrystalSpawnCAP"}}

#: A page's own text, with the highlighting taken back off. What a reader sees
#: where `style` is stripped, and what these tests are about: the colour is an
#: extra, so a test that had to know about it would be testing the wrong thing.
_SPAN = re.compile(r"</?span[^>]*>")


def bare(page: str) -> str:
    return _SPAN.sub("", page).replace("&gt;", ">").replace("&lt;", "<")


def rule(key: str, formula: str, **kwargs: object) -> Deciphered:
    return Deciphered(
        function=kwargs.get("function", "ArbitraryCode"),  # type: ignore[arg-type]
        key=key,
        formula=formula,
        calls=kwargs.get("calls", []),  # type: ignore[arg-type]
        state=kwargs.get("state", []),  # type: ignore[arg-type]
        size=len(formula),
        params=kwargs.get("params", []),  # type: ignore[arg-type]
        whole=kwargs.get("whole", False),  # type: ignore[arg-type]
    )


class TestAnchors:
    def test_matches_github_style(self) -> None:
        assert anchor("Crystal Spawn") == "crystal-spawn"
        assert anchor("WOAH, THAT WAS FAST!") == "woah-that-was-fast"


class TestFolding:
    """The width backstop, which lives in `logic.layout`.

    It is the backstop and not the rule, because the read pass goes in front of
    it: `wrap(deep=True, width=WRAP)` breaks where a line holds two reads
    and this catches whatever is still too wide.
    """

    def test_short_formulas_are_left_alone(self) -> None:
        assert _fold("1 + 2", 88) == ["1 + 2"]

    def test_existing_line_breaks_are_respected(self) -> None:
        assert _fold("if x:\n    y", 88) == ["if x:", "    y"]

    def test_a_long_product_breaks_at_its_terms(self) -> None:
        formula = (
            "(5 * A + (1 + Talent(1, 26) / 100) * (1 + Shrine(6) / 100) "
            "* (1 + Stamp(\"X\") / 100) * (1 + Card(14) / 100)) / 2e3"
        )
        lines = _fold(formula, 60)
        assert len(lines) > 2
        assert lines[0].startswith("(")
        assert all(line.strip().startswith(("+", "*", "/", "(")) for line in lines[1:])

    def test_folding_does_not_lose_anything(self) -> None:
        formula = "(" + " + ".join(f"term{i}" for i in range(40)) + ") / 2"
        rejoined = " ".join(line.strip() for line in _fold(formula, 60))
        assert rejoined.replace("  ", " ") == formula


class TestRuleSection:
    def test_the_return_keyword_is_dropped(self) -> None:
        out = rule_section(rule("QuestEXP", "return 1 + StampBonus()"), KNOWN)
        assert "return" not in bare(out)
        assert "1 + StampBonus()" in bare(out)

    def test_calls_and_state_are_listed(self) -> None:
        out = rule_section(
            rule("X", "return A()", calls=["A"], state=["DNSM"]), KNOWN
        )
        assert "**Uses:** `A`" in out
        assert "**Reads:** `DNSM`" in out

    def test_a_reference_to_another_rule_links_to_it(self) -> None:
        out = rule_section(
            rule("CrystalEmbiggener", 'return ArbitraryCode("CrystalSpawn")'), KNOWN
        )
        assert "[CrystalSpawn](#crystal-spawn)" in out or "#crystalspawn" in out
        assert "**Follows on to:**" in out

    def test_a_reference_to_an_unknown_key_is_not_linked(self) -> None:
        out = rule_section(rule("X", 'return StampBonus("NotARule")'), KNOWN)
        assert "**Follows on to:**" not in out

    def test_the_formula_is_fenced_unless_colour_is_asked_for(self) -> None:
        # The source is read as text as well as rendered, and a span per token
        # makes the 57 pages six times the size with lines of 6,900 characters.
        out = rule_section(rule("X", "return 1"), KNOWN)
        assert out.count("```") == 2
        assert "<span" not in out

    def test_the_fence_is_tagged_python_so_github_colours_it(self) -> None:
        # GitHub strips the `style` a `<pre>` would carry but highlights a
        # tagged fence server-side. A Python lexer is wrong about `then` and
        # `is not set`, and right about the other 94% of lines, for free.
        assert "```python" in rule_section(rule("X", "return 1"), KNOWN)

    def test_colour_swaps_the_fence_for_a_pre_block(self) -> None:
        # A fence renders nothing inside it, so colour and a fence cannot both
        # be had. `<pre>` is the container that can carry spans.
        out = rule_section(rule("X", "return 1"), KNOWN, colour=True)
        assert "```" not in out
        assert out.count("<pre>") == 1 and out.count("</pre>") == 1
        assert "<span" in out

    def test_a_coloured_rules_own_text_is_escaped_but_not_otherwise_touched(self) -> None:
        out = rule_section(rule("X", "return a < b and c > d"), KNOWN, colour=True)
        assert "&lt;" in out and "&gt;" in out
        assert "a < b and c > d" in bare(out)

    def test_a_fenced_rule_is_the_build_own_text_with_nothing_escaped(self) -> None:
        # Inside a fence the rule's own characters mean nothing to a markdown
        # parser, which is the whole reason a fence needs no escaping.
        out = rule_section(rule("X", "return a < b and c > d"), KNOWN)
        assert "a < b and c > d" in out
        assert "&lt;" not in out

    def test_inputs_are_listed_when_the_rule_has_them(self) -> None:
        out = rule_section(rule("X", "return t + i", params=["t", "i"]), KNOWN)
        assert "**Inputs:** `t`, `i`" in out

    def test_a_rule_with_no_inputs_shows_no_inputs_line(self) -> None:
        assert "**Inputs:**" not in rule_section(rule("X", "return 1"), KNOWN)

    def test_a_whole_function_rule_says_which_it_is(self) -> None:
        # Such a rule's heading is its own page's name, which on its own reads
        # like one rule of several that happens to share it. Without this line
        # a reader goes looking for the others.
        out = rule_section(
            rule("CritChance", "return 5", function="CritChance", whole=True), KNOWN
        )
        assert "**The whole function.**" in out

    def test_a_branch_says_nothing_of_the_kind(self) -> None:
        assert "**The whole function.**" not in rule_section(rule("X", "return 1"), KNOWN)


class TestPages:
    def test_a_function_page_has_contents_and_sections(self) -> None:
        page = function_page(
            "ArbitraryCode",
            [rule("CrystalSpawn", "return 1"), rule("QuestEXP", "return 2")],
            KNOWN,
        )
        assert page.startswith("# ArbitraryCode")
        assert "## Contents" in page
        assert "### CrystalSpawn" in page and "### QuestEXP" in page
        assert "[← index](README.md)" in page

    def test_a_page_holding_one_rule_says_rule_rather_than_rules(self) -> None:
        # 113 of the 187 pages hold exactly one, which is what makes the plural
        # worth spelling: a hundred pages announcing "1 rules" reads as a bug in
        # the counting rather than as a function with one rule in it.
        page = function_page("CritChance", [rule("CritChance", "return 5")], KNOWN)
        assert "1 rule, rewritten" in page

    def test_the_index_lists_every_function_with_counts(self) -> None:
        page = index_page([("ArbitraryCode", 24), ("Holes", 102)], "1.19")
        assert "| [Holes](Holes.md) | 102 |" in page
        assert "126 rules across 2 functions" in page
        assert "1.19" in page


class TestAgainstTheRealBundle:
    pytestmark = pytest.mark.slow

    def test_writing_every_page(
        self, tmp_path: Path, real_decipherer: Decipherer
    ) -> None:
        from idleonwikibot.core.logic.markdown import write_all

        written = write_all("1.19", tmp_path, real_decipherer)
        assert len(written) > 50
        index = (tmp_path / "README.md").read_text(encoding="utf-8")
        assert "| Function | Rules |" in index
        arbitrary = (tmp_path / "ArbitraryCode.md").read_text(encoding="utf-8")
        assert "### CrystalSpawn" in arbitrary
        assert "CMON OUT CRYSTALS" in arbitrary
