"""A bonus's name keeps the game's abbreviations in capitals; a file name is cased plainly."""

from __future__ import annotations

from idleonwikibot.core.wiki.row_patterns import ABBREVIATIONS, cased


def test_a_name_keeps_the_abbreviations_and_cases_every_other_word() -> None:
    assert cased("VALUE_GMO", ABBREVIATIONS) == "Value GMO"
    assert cased("FORGE_EXP_GAIN", ABBREVIATIONS) == "Forge EXP Gain"
    assert cased("PUFF_PUFF_GO", ABBREVIATIONS) == "Puff Puff Go"


def test_without_the_abbreviations_every_word_is_cased() -> None:
    assert cased("VALUE_GMO") == "Value Gmo"
