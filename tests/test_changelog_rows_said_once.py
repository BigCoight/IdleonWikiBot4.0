"""A changelog table draws what reads the same once."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.changelog_page.rows import said_once


def _row(key: str, name: str, after: str) -> dict[str, Json]:
    return {"name": name, "key": key, "fields": [{"label": "Misc1", "before": "1", "after": after}]}


def test_a_copy_changed_alike_is_drawn_once_under_the_first_key() -> None:
    rows = [_row("Nametag46", "Wreath", "2"), _row("NametagReplica46", "Wreath", "2")]
    assert said_once(rows) == rows[:1]


def test_rows_that_differ_in_name_or_change_are_all_drawn() -> None:
    rows = [_row("A", "Wreath", "2"), _row("B", "Wreath", "3"), _row("C", "Holly", "2")]
    assert said_once(rows) == rows
