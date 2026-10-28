"""The record a shape gives, from its holes' values, in the order they are declared.

A fact's record is its holes, named as its model names them. What a model nests
is declared, not computed:

- **rows**: an ``Each`` piece's matches as ``[{hole: value}]`` under one name,
  or keyed by one hole; ``distinct`` reads a one-hole piece's values once each,
  from least to most;
- **layout**: holes gathered under one name, as a mapping (``("a", "b")``), a
  list (``["a", "b"]``), or the rows of a table whose columns the code gives as
  lists of one length (``Columns({"text": "texts", "hours": "hours"})``);
- **agree**: pairs of holes the code must give one value, the second left out;
- **spread**: holes whose mapping (a composite hole's) is laid into the
  record in the hole's place;
- **as_long**: pairs of list holes the code must give as many entries, one
  per row of the same table;
- a :class:`~facts.shapes.holes.Text` with ``split_by`` split on that hole's
  value, which is left out; a :class:`~facts.shapes.scratch.Pushed` with
  ``index`` given its index first.

Holes named in ``checks`` are read to confirm the code and left out.
"""

from __future__ import annotations

import json
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.holes import HoleType, Text
from idleonwikibot.facts.shapes.inside import laid_out
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.facts.shapes.values import dug, entries, number, table


@dataclass(frozen=True, slots=True)
class Columns:
    """A table's rows from list holes of one length: ``{column: hole}``."""

    of: Mapping[str, str]

    def __iter__(self) -> Iterator[str]:
        return iter(self.of.values())

    def rows(self, values: Mapping[str, Json]) -> list[dict[str, Json]]:
        """The rows, one per entry of the columns.

        Raises:
            FactNotFound: If the columns differ in length.
        """
        lengths = {hole: _length(values[hole]) for hole in self.of.values()}
        if len(set(lengths.values())) != 1:
            raise FactNotFound(f"the columns {lengths} differ in length")
        return [dict(zip(self.of, row, strict=True)) for row in zip(*(entries(values[hole]) for hole in self.of.values()), strict=True)]


#: Holes gathered under one name: a mapping (a tuple of holes), a list, or a table.
type Layout = Mapping[str, tuple[str, ...] | list[str] | Columns]


@dataclass(frozen=True, slots=True)
class Rows:
    """One ``Each`` piece's holes, and how the record holds its matches."""

    names: tuple[str, ...]
    into: str
    keyed: str | None = None
    distinct: bool = False
    #: Holes whose mapping is laid into the row, in the hole's place.
    spread: tuple[str, ...] = ()
    #: Where keys matched again are listed; None refuses a key read two ways.
    repeated: str | None = None


def assembled(
    values: Mapping[str, Json],
    holes: Mapping[str, HoleType],
    rows: Sequence[Rows] = (),
    checks: Sequence[str] = (),
    layout: Layout | None = None,
    agree: Sequence[tuple[str, str]] = (),
    as_long: Sequence[tuple[str, str]] = (),
    spread: Sequence[str] = (),
) -> dict[str, Json]:
    """The record from ``values``, as the module docstring lays it out.

    Raises:
        FactNotFound: If two agreeing holes read differently, two holes of one
            table differ in length, or a key of a keyed row reads two ways.
    """
    for first, second in as_long:
        if _length(values[first]) != _length(values[second]):
            raise FactNotFound(f"holes {first} and {second} hold {_length(values[first])} and {_length(values[second])} entries, wanted as many")
    for first, second in agree:
        if values[first] != values[second]:
            raise FactNotFound(f"holes {first} and {second} read {values[first]!r} and {values[second]!r}, wanted one value")
    layout = layout or {}
    hidden = {*checks, *(second for _first, second in agree)}
    hidden |= {hole.split_by for hole in holes.values() if isinstance(hole, Text) and hole.split_by is not None}
    grouped = {name: one for one in rows for name in one.names}
    placed = {member: key for key, members in layout.items() for member in members}
    record: dict[str, Json] = {}
    for name, hole in holes.items():
        if name in hidden:
            continue
        if name in grouped:
            one = grouped[name]
            if one.into not in record:
                record[one.into], again = _gathered(one, values)
                if one.repeated is not None:
                    record[one.repeated] = again
        elif name in placed:
            key = placed[name]
            if key not in record:
                record[key] = _placed(layout[key], values, spread)
        elif name in spread:
            record.update(table(values[name]))
        else:
            if isinstance(hole, Pushed) and hole.index is not None:
                record[hole.index] = values[hole.index]
            split = hole.split_by if isinstance(hole, Text) else None
            parts: list[Json] = []
            if split is not None:
                parts.extend(dug(values[name], str).split(dug(values[split], str)))
            record[name] = parts if split is not None else values[name]
    return record


def _length(value: Json) -> int:
    """The length of a list, a map or a text."""
    if isinstance(value, list | dict | str):
        return len(value)
    raise FactNotFound(f"{value!r} has no length")


def _placed(members: Columns | list[str] | tuple[str, ...], values: Mapping[str, Json], spread: Sequence[str]) -> Json:
    """One group of the layout: a table's rows, a list's values, or a mapping of
    the members, a member ``spread`` names having its mapping laid into it."""
    if isinstance(members, Columns):
        return [*members.rows(values)]
    if isinstance(members, list):
        return [values[m] for m in members]
    return laid_out({m: values[m] for m in members}, tuple(spread))


def _gathered(rows: Rows, values: Mapping[str, Json]) -> tuple[Json, list[Json]]:
    """An ``Each`` piece's matches as rows, keyed by one hole, or distinct;
    and the keys matched again, each once, where ``rows.repeated`` keeps a
    key's first match.

    Raises:
        FactNotFound: If two matches of one key read differently, and the
            rows keep no repeats.
    """
    if rows.distinct:
        held = entries(values[rows.names[0]])
        ordered: list[Json] = (
            [*sorted({dug(one, str) for one in held})] if all(isinstance(one, str) for one in held)
            else [*sorted({number(one) for one in held})]
        )
        return ordered, []
    listed: list[dict[str, Json]] = [
        {key: value for name, one in zip(rows.names, row, strict=True)
         for key, value in (table(one).items() if name in rows.spread else [(name, one)])}
        for row in zip(*(entries(values[name]) for name in rows.names), strict=True)
    ]
    if rows.keyed is None:
        return [*listed], []
    others = [name for name in rows.names if name != rows.keyed]
    keyed: dict[str, Json] = {}
    again: list[Json] = []
    for row in listed:
        value = row[others[0]] if len(others) == 1 else {name: row[name] for name in others}
        key = row[rows.keyed]
        slot = key if isinstance(key, str) else json.dumps(key)
        if slot in keyed and rows.repeated is not None:
            again.extend([key] if key not in again else [])
        elif slot in keyed and keyed[slot] != value:
            raise FactNotFound(f"{rows.keyed} {key!r} reads {keyed[slot]!r} in one match and {value!r} in another")
        keyed.setdefault(slot, value)
    return keyed, again
