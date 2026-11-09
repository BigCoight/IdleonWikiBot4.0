"""A JSON object read back is told from any other value by its text keys."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import is_entry


def test_a_mapping_keyed_by_text_is_an_entry() -> None:
    assert is_entry({"kind": "add", "per": 3})
    assert is_entry({})


def test_anything_else_is_not() -> None:
    assert not is_entry({1: "a"})
    assert not is_entry(["kind"])
    assert not is_entry("kind")
    assert not is_entry(None)
