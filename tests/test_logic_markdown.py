"""Tests for the markdown rendering of deciphered logic."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.logic.markdown import (
    _fold,
    anchor,
    function_page,
    index_page,
    rule_section,
)
from idleonwikibot.logic.report import Deciphered

KNOWN = {"ArbitraryCode": {"CrystalSpawn", "CrystalSpawnCAP"}}


def rule(key: str, formula: str, **kwargs: object) -> Deciphered:
    return Deciphered(
        function=kwargs.get("function", "ArbitraryCode"),  # type: ignore[arg-type]
        key=key,
        formula=formula,
        calls=kwargs.get("calls", []),  # type: ignore[arg-type]
        state=kwargs.get("state", []),  # type: ignore[arg-type]
        size=len(formula),
        params=kwargs.get("params", []),  # type: ignore[arg-type]
    )


class TestAnchors:
    def test_matches_github_style(self) -> None:
        assert anchor("Crystal Spawn") == "crystal-spawn"
        assert anchor("WOAH, THAT WAS FAST!") == "woah-that-was-fast"


class TestFolding:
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
        assert "return" not in out
        assert "1 + StampBonus()" in out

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

    def test_the_formula_is_fenced(self) -> None:
        assert rule_section(rule("X", "return 1"), KNOWN).count("```") == 2

    def test_inputs_are_listed_when_the_rule_has_them(self) -> None:
        out = rule_section(rule("X", "return t + i", params=["t", "i"]), KNOWN)
        assert "**Inputs:** `t`, `i`" in out

    def test_a_rule_with_no_inputs_shows_no_inputs_line(self) -> None:
        assert "**Inputs:**" not in rule_section(rule("X", "return 1"), KNOWN)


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

    def test_the_index_lists_every_function_with_counts(self) -> None:
        page = index_page([("ArbitraryCode", 24), ("Holes", 102)], "1.19")
        assert "| [Holes](Holes.md) | 102 |" in page
        assert "126 rules across 2 functions" in page
        assert "1.19" in page


class TestAgainstTheRealBundle:
    def test_writing_every_page(self, tmp_path: Path) -> None:
        from idleonwikibot.extract.source import GameNotFound
        from idleonwikibot.logic.markdown import write_all
        from idleonwikibot.logic.report import Decipherer

        # The decipherer is passed rather than defaulted, because defaulting it
        # read whatever Steam had installed under whatever name the caller gave.
        # The `except` is narrow for the same reason this test caught nothing for
        # a while: a bare `except Exception` turned a signature error into
        # "game not installed" and the run stayed green.
        try:
            decipherer = Decipherer("1.19")
        except (GameNotFound, FileNotFoundError, OSError):  # pragma: no cover
            pytest.skip("game bundle not available")
        written = write_all("1.19", tmp_path, decipherer)
        assert len(written) > 50
        index = (tmp_path / "README.md").read_text(encoding="utf-8")
        assert "| Function | Rules |" in index
        arbitrary = (tmp_path / "ArbitraryCode.md").read_text(encoding="utf-8")
        assert "### CrystalSpawn" in arbitrary
        assert "CMON OUT CRYSTALS" in arbitrary
