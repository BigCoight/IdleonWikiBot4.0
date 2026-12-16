"""A page's ``values`` table holds its declared table's values and its `Values` blocks together."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.blocks import Values, values_table
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.cards.card_repo import CardRepo


class _Fixed(Values):
    """A block whose rows are given, for the table's own shape."""

    def published(self, source: Source) -> Json:
        return [{"least": 1}]


def _source() -> Source:
    return Source.__new__(Source)


def test_blocks_sit_beside_the_declared_values() -> None:
    held: Json = {"key": "key", "values": {"grids": {"a": 1}}, "rows": [], "fields": []}
    table = values_table(_source(), {"sword": _Fixed(CardRepo)}, held)
    assert table["values"] == {"grids": {"a": 1}, "sword": [{"least": 1}]}


def test_a_block_at_a_held_path_refuses() -> None:
    held: Json = {"values": {"sword": []}}
    with pytest.raises(ValueError, match="sword"):
        values_table(_source(), {"sword": _Fixed(CardRepo)}, held)


def test_no_declared_table_holds_only_the_blocks() -> None:
    assert values_table(_source(), {"sword": _Fixed(CardRepo)})["values"] == {"sword": [{"least": 1}]}
