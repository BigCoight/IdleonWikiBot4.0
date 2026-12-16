"""A page's ``values`` table holds its declared table's values and its `Values` blocks together."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.blocks import with_values

BLOCKS: Json = {"key": "key", "values": {"sword": [{"least": 1}]}, "rows": [], "fields": []}


def test_blocks_sit_beside_the_declared_values() -> None:
    held: Json = {"key": "key", "values": {"grids": {"a": 1}}, "rows": [], "fields": []}
    assert with_values(held, BLOCKS, "values")["values"] == {"grids": {"a": 1}, "sword": [{"least": 1}]}


def test_a_block_at_a_held_path_refuses() -> None:
    with pytest.raises(ValueError, match="sword"):
        with_values({"values": {"sword": []}}, BLOCKS, "values")


def test_a_table_without_values_takes_the_blocks_before_its_rows() -> None:
    table = with_values({"key": "key", "rows": [], "fields": []}, BLOCKS, "values")
    assert list(table) == ["key", "values", "rows", "fields"]
    assert table["values"] == {"sword": [{"least": 1}]}
