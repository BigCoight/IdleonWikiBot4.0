"""A page-input term read as code."""

from __future__ import annotations

import pytest

from idleonwikibot.repos._core.rule_terms import call_index, call_numbers, slot_of


def test_a_call_passes_its_numbers_after_its_key() -> None:
    assert call_numbers('Holes("B_UPG",24,1)') == [24, 1]


def test_a_read_names_its_slot_with_inputs_bound() -> None:
    assert slot_of("Holes[13][t]", {"t": 40}) == ("Holes", (13, 40))
    assert slot_of("Holes[26][3]", {}) == ("Holes", (26, 3))


def test_a_keyless_call_passes_one_index() -> None:
    assert call_index("Companions(135)") == 135
    with pytest.raises(ValueError, match="not one whole number"):
        call_index('Holes("B_UPG",24,1)')
