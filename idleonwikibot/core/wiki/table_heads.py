"""Heads and lines a table's values work out from a subject method's rows: records whose list fields
(a ship's costs, a trophy's pays) give the columns."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from typing import TypeGuard

from idleonwikibot.core.extract.game_values import Json

#: A method table's rows: the records a subject's method makes.
type Records = Sequence[Mapping[str, Json]]


def is_record(row: object) -> TypeGuard[Mapping[str, Json]]:
    """Whether a table's row is a published record (a map), as a declared table's values are given."""
    return isinstance(row, Mapping)


def row_list(row: Mapping[str, Json], field: str) -> list[Json]:
    """A record row's list field (a method's row: its cells, costs or names).

    Raises:
        TypeError: If the field holds no list.
    """
    found = row[field]
    if not isinstance(found, list):
        raise TypeError(f"{field} holds {type(found).__name__}, not a list")
    return found


def first_row_list(rows: Sequence[Mapping[str, Json]], field: str) -> list[Json]:
    """The first row's list field (:func:`row_list`), what a table's heads are counted from; none without rows."""
    return row_list(rows[0], field) if rows else []


def first_row_values(field: str) -> Callable[[Records], list[Json]]:
    """A table value: the first row's list ``field`` as it stands (:func:`first_row_list`)."""

    def values(rows: Records) -> list[Json]:
        return first_row_list(rows, field)

    return values


def records_in(values: list[Json]) -> list[dict[str, Json]]:
    """A list field's records, each a map.

    Raises:
        TypeError: For an entry that is not a map.
    """
    found: list[dict[str, Json]] = []
    for one in values:
        if not isinstance(one, dict):
            raise TypeError(f"a record list holds {type(one).__name__}")
        found.append(one)
    return found


def blank_heads(field: str) -> Callable[[Records], list[str]]:
    """A table's heads: one blank per entry of the first row's list ``field`` (heading rows name them)."""

    def heads(rows: Records) -> list[str]:
        return [""] * len(first_row_list(rows, field))

    return heads


def numbered_heads(field: str, start: int = 1, named: Callable[[int], str] = str) -> Callable[[Sequence[object]], list[str]]:
    """A table's heads: each entry of the first row's list ``field`` numbered from ``start``, each number
    as ``named`` writes it. Typed over any rows: a declared table's values are given its published records."""

    def heads(rows: Sequence[object]) -> list[str]:
        records = [one for one in rows if is_record(one)]
        return [named(at) for at in range(start, len(first_row_list(records, field)) + start)]

    return heads


def record_line(field: str, entry: str, before: str = "", after: str = "") -> Callable[[Records], str]:
    """A line under a table: each record of the first row's list ``field`` written by ``entry``
    (``"{name} {tier}"``), joined by commas between ``before`` and ``after``; nothing without rows."""

    def line(rows: Records) -> str:
        found = records_in(first_row_list(rows, field))
        return before + ", ".join(entry.format_map(one) for one in found) + after if rows else ""

    return line


def widest_heads(field: str, named: Callable[[int], str] = str) -> Callable[[Records], list[str]]:
    """A table's heads: one per entry of the longest list ``field`` any row holds, numbered from 1."""

    def heads(rows: Records) -> list[str]:
        return [named(at) for at in range(1, max((len(row_list(one, field)) for one in rows), default=0) + 1)]

    return heads


def listed_heads(field: str) -> Callable[[Records], list[str]]:
    """A table's heads: the entries of the first row's list ``field``, as text."""

    def heads(rows: Records) -> list[str]:
        return [str(one) for one in first_row_list(rows, field)]

    return heads


def first_row_line(template: str) -> Callable[[Records], str]:
    """A line from the first row's fields written into ``template`` (``"Effect (Base/{node_for_jewels} Node)"``);
    nothing without rows."""

    def line(rows: Records) -> str:
        return template.format_map(rows[0]) if rows else ""

    return line

