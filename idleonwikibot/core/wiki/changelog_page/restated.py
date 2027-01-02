"""Rows another table of the same build says: a shop's list of the upgrades that have a table of their own."""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping, Sequence

from idleonwikibot.core.wiki.changelog_page.marking import marking
from idleonwikibot.core.wiki.history.shapes import SIDES, Entry, objects, text
from idleonwikibot.overrides.constants import bot_parameter

#: A name's drawing (``{{ItemDisplay|Iron Ore}}``), and what two tables of one thing mark its amounts with apart.
_DRAWN = re.compile(r"\{\{\w+\|([^{}|]*)[^{}]*\}\}")
_AMOUNT = re.compile(r"\{[^{}]*\}x?|\bx\b|[^a-z]")


#: The letters from which a name's first half tells it from the others.
HALF = bot_parameter(12, why="shorter ones begin several names of a table")


def _called(name: str) -> str:
    """A name's words alone, to compare."""
    return _AMOUNT.sub("", _DRAWN.sub(r"\1", name).lower())


def _names(row: Entry) -> Iterator[str]:
    """What a row is called, and the elements it holds."""
    yield _called(text(row, "name"))
    for one in objects(row.get("fields")):
        yield from (_called(text(held, "label")) for held in objects(one.get("inside")))


def _among(name: str, names: set[str]) -> bool:
    """Whether a name is one of ``names``, or the first half of one: a shop's list may hold a text in two."""
    return name in names or (len(name) >= HALF and any(one.startswith(name) for one in names))


def without_restated(tables: Sequence[Entry]) -> list[Entry]:
    """The tables without each row that a table its system names (``said_by``) draws under the same name.

    The row stays where the other table does not hold it, as on a build before that table's own. A table left
    with no row is dropped.
    """
    drawn: Mapping[str, Entry] = {text(one, "repository"): one for one in tables}
    kept: list[Entry] = []
    for table in tables:
        others = [drawn[one] for one in marking().said_by(text(table, "repository")) if one in drawn]
        rows = [row for other in others for side in SIDES for row in objects(other.get(side))]
        if not rows:
            kept.append(table)
            continue
        names = {name for row in rows for name in _names(row)}
        left = {side: [row for row in objects(table.get(side)) if not _among(_called(text(row, "name")), names)] for side in SIDES}
        if any(left.values()):
            kept.append({**{key: value for key, value in table.items() if key not in SIDES},
                         **{side: list(held) for side, held in left.items() if held}})
    return kept
