"""wiki-update's reach finder: a change a module reads by key reaches every reader."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.wiki.update_checks import affected

READERS = ["Mining", "Smithing", "Fishing"]
TEXTS: dict[str, str | None] = {
    "Mining": "{{#invoke:Skilling|nodes|Mining}}",
    "Smithing": "{{#invoke:Skilling|forgeTimes}}",
    "Fishing": "{{#invoke:Skilling|fish}}",
}


def _page(forge: int, agi: int, exp: int = 4) -> str:
    stats = f'"stats": {{"AGI": {{"x": {agi}}}}}'
    fish = f'"fish": {{"key": "name", "rows": [{{"name": "Goldfish", "exp": {exp}}}], "fields": []}}'
    values = f'"values": {{"key": "", "values": {{"forge": [{forge}]}}, "rows": [], "fields": []}}'
    return f'{{"_generated": {{"from": "x"}}, {stats}, "_tables": {{{fish}, {values}}}}}'


def _read(pages: Sequence[str]) -> dict[str, str | None]:
    return {one: TEXTS.get(one) for one in pages}


def test_a_changed_table_value_reaches_every_reader() -> None:
    assert affected(READERS, _page(1, 1), _page(2, 1), {}, _read) == sorted(READERS)


def test_a_changed_top_level_map_reaches_every_reader() -> None:
    assert affected(READERS, _page(1, 1), _page(1, 2), {}, _read) == sorted(READERS)


def test_a_changed_row_reaches_only_the_pages_naming_its_table() -> None:
    assert affected(READERS, _page(1, 1), _page(1, 1, exp=5), {}, _read) == ["Fishing"]
