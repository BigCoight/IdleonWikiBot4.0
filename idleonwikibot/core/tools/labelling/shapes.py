"""A section's shape: measured, offered as presets, and read into rows.

**Measured, then chosen.** :func:`dimensions` says what each level of a section
holds and how many, from the top down; :func:`presets` lists the shapes those
levels fit; a person picks one and names its levels. The presets are the shapes
the table-backed repositories already read (``.claude/context/state/
table_shapes.md``): flat rows, n-level nesting, a dict keyed by id, a flat list
cut into fixed-size groups, and parallel lists zipped -- each optionally inside
one element of a ragged section, and with each value split on a separator.

**One reading.** :func:`rows` is the only place a shape turns a section into
rows: the screen's columns, the preview and the generated test all take their
rows from it, and :mod:`.builds` writes the ``build()`` that reads the same
rows, which the test then proves.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import Any

#: The shapes a section may be labelled as.
PRESETS = ("flat", "nested", "dict", "groups", "parallel")

#: Separators a list of packed strings is offered as split on, likeliest first.
SEPARATORS = ("|", ",", ";", "~", " ")

#: Group widths offered for a flat list of values.
GROUP_WIDTHS = range(2, 9)

#: A list of scalars this long or longer is offered as fixed-size groups.
GROUPS_FROM = 6


class ShapeError(ValueError):
    """The section does not have the shape the labels say."""


@dataclass(slots=True)
class Shape:
    """How a section's rows are read.

    ``levels`` names the positions above a row, outermost first: a nested
    section's ``["world", "position"]``, a dict's ``["name"]``. Each becomes a
    field of the model. Flat rows, groups and parallel lists have none: their
    row number keys them, as it does today.
    """

    preset: str = "flat"
    levels: list[str] = field(default_factory=list)
    #: The element of the section the rows sit in; None for the section itself.
    element: int | None = None
    #: Split each value on this to make a row; empty where values are rows.
    separator: str = ""
    #: Each value is one cell (a list of scalars read as one column).
    single: bool = False
    #: Values per row, for ``groups``.
    group: int = 0
    #: The section's elements read as columns, for ``parallel``, in column order.
    columns: list[int] = field(default_factory=list)

    def depth(self) -> int:
        """How many list levels are walked above a row (``nested`` only)."""
        return len(self.levels) if self.preset == "nested" else 1


@dataclass(frozen=True, slots=True)
class Level:
    """One level of a section: what its containers hold, and how many."""

    depth: int
    #: ``list``, ``dict``, ``value``, or several joined with ``/``.
    kind: str
    #: How many containers (or values) sit at this level.
    count: int
    #: The fewest and most entries one container here holds; 0 for values.
    smallest: int
    largest: int


@dataclass(frozen=True, slots=True)
class Row:
    """One row a shape reads: where it sits, and its cells."""

    #: The position (or dict key) at each level above the row, outermost first.
    place: tuple[int | str, ...]
    cells: list[Any]


def dimensions(data: Any) -> list[Level]:
    """Each level of ``data`` from the top: what it holds and the size range."""
    found: list[Level] = []
    here = [data]
    depth = 0
    while here:
        kinds = sorted({_kind(one) for one in here})
        sizes = [len(one) for one in here if isinstance(one, list | dict)]
        found.append(
            Level(depth, "/".join(kinds), len(here), min(sizes, default=0), max(sizes, default=0))
        )
        below: list[Any] = []
        for one in here:
            below.extend(one.values() if isinstance(one, dict) else one if isinstance(one, list) else [])
        here = below
        depth += 1
    return found


def _kind(value: Any) -> str:
    return "dict" if isinstance(value, dict) else "list" if isinstance(value, list) else "value"


def presets(data: Any) -> list[Shape]:
    """The shapes ``data`` fits, each with its parameters filled in, likeliest first."""
    if isinstance(data, dict):
        if data and all(isinstance(one, list) for one in data.values()):
            return [Shape("dict", ["name"])]
        return []
    if not isinstance(data, list) or not data:
        return []
    if all(not isinstance(one, list | dict) for one in data):
        return _over_values(data)
    if all(isinstance(one, list) for one in data):
        return _over_lists(data)
    return [Shape("flat", element=_first_list(data))]


def _over_values(data: list[Any]) -> list[Shape]:
    """A list of scalars: packed strings, groups, or one column."""
    found = []
    texts = [one for one in data if isinstance(one, str)]
    for separator in SEPARATORS:
        if texts and all(separator in one for one in texts):
            found.append(Shape("flat", separator=separator))
            break
    if len(data) >= GROUPS_FROM:
        widths = [width for width in GROUP_WIDTHS if len(data) % width == 0]
        found.extend(Shape("groups", group=width) for width in widths[:2])
    found.append(Shape("flat", single=True))
    return found


def _over_lists(data: list[Any]) -> list[Shape]:
    """A list of lists: flat rows, nesting, or ragged entries read as columns."""
    depth = _row_depth(data)
    found = []
    if depth > 1:
        names = [f"level_{n}" for n in range(1, depth)] + ["position"]
        found.append(Shape("nested", names))
    if depth == 1:
        found.append(Shape("flat"))
    lengths = {len(one) for one in data}
    if len(lengths) > 1 or depth != 1:
        found.append(Shape("flat", element=_first_list(data)))
        if len(data) > 1:
            found.append(Shape("parallel", columns=[0, 1]))
    return found or [Shape("flat")]


def _row_depth(data: list[Any]) -> int:
    """How many list levels lie above rows of scalars; 0 where no depth fits all."""
    here: list[Any] = [data]
    for depth in range(1, 12):
        below = [one for container in here for one in container]
        if not all(isinstance(one, list) for one in below):
            return 0
        if all(not isinstance(cell, list | dict) for one in below for cell in one):
            return depth
        here = below
    return 0


def _first_list(data: list[Any]) -> int:
    return next((n for n, one in enumerate(data) if isinstance(one, list)), 0)


def rows(data: Any, shape: Shape) -> list[Row]:
    """Every row ``shape`` reads from ``data``.

    Raises:
        ShapeError: Where ``data`` is not that shape, naming the first place it
            is not.
    """
    if shape.preset not in PRESETS:
        raise ShapeError(f"{shape.preset!r} is not a shape: {', '.join(PRESETS)}")
    if shape.preset == "parallel":
        return _parallel(data, shape)
    source = _element(data, shape)
    if shape.preset == "dict":
        if not isinstance(source, dict):
            raise ShapeError(f"The section is a {_kind(source)}, not a dict")
        return [Row((str(key),), cells(value, shape, key)) for key, value in source.items()]
    if not isinstance(source, list):
        raise ShapeError(f"The section is a {_kind(source)}, not a list")
    if shape.preset == "groups":
        return _groups(source, shape)
    return [Row(place, cells(value, shape, place)) for place, value in _walk(source, shape.depth())]


def _element(data: Any, shape: Shape) -> Any:
    if shape.element is None:
        return data
    if not isinstance(data, list) or not 0 <= shape.element < len(data):
        raise ShapeError(f"The section has no element {shape.element}")
    return data[shape.element]


def _walk(source: list[Any], depth: int, above: tuple[int, ...] = ()) -> Iterator[tuple[tuple[int, ...], Any]]:
    """Each value ``depth`` list levels down, with its position at every level."""
    for index, value in enumerate(source):
        place = (*above, index)
        if depth == 1:
            yield place, value
        elif isinstance(value, list):
            yield from _walk(value, depth - 1, place)
        else:
            raise ShapeError(f"{_where(place)} is a {_kind(value)}, not a list")


def cells(value: Any, shape: Shape, place: Any = ()) -> list[Any]:
    """One value as a row: split on the separator, wrapped, or a list as it is."""
    if shape.separator:
        return str(value).split(shape.separator)
    if shape.single:
        return [value]
    if not isinstance(value, list):
        raise ShapeError(f"{_where(place)} is a {_kind(value)}, not a row")
    return value


def _groups(source: list[Any], shape: Shape) -> list[Row]:
    if shape.group < 1:
        raise ShapeError("Say how many values make one row")
    whole = len(source) // shape.group
    return [
        Row((index,), source[shape.group * index : shape.group * (index + 1)])
        for index in range(whole)
    ]


def _parallel(data: Any, shape: Shape) -> list[Row]:
    if not isinstance(data, list) or not shape.columns:
        raise ShapeError("Name the section's elements that are the columns")
    missing = [one for one in shape.columns if not 0 <= one < len(data) or not isinstance(data[one], list)]
    if missing:
        raise ShapeError(f"Elements {missing} are not lists of the section")
    reach = min(len(data[one]) for one in shape.columns)
    return [Row((index,), [data[one][index] for one in shape.columns]) for index in range(reach)]


def _where(place: Any) -> str:
    if isinstance(place, tuple):
        return "Row " + "".join(f"[{one}]" for one in place)
    return f"Row {place}"


def address(shape: Shape, column: int | None) -> list[str] | None:
    """Where a game read names ``column``, after the section's name: ``*`` for any.

    ``None`` for a column no read can name: a value split on a separator, or
    cut from a run of groups, is read at a computed index. ``column=None``
    addresses a read whose column is computed.
    """
    if shape.separator or shape.preset == "groups":
        return None
    if shape.preset == "parallel":
        return None if column is None else [str(shape.columns[column]), "*"]
    head = [] if shape.element is None else [str(shape.element)]
    return [*head, *["*"] * shape.depth(), "*" if column is None else str(column)]


def fixture(data: Any, shape: Shape) -> Any:
    """The smallest section that holds just the first row, where the first row sits.

    The generated test writes it as the section and asserts the row it reads.
    """
    first = rows(data, shape)[0]
    if shape.preset == "parallel":
        held: list[list[Any]] = [[] for _ in range(max(shape.columns) + 1)]
        for column, cell in zip(shape.columns, first.cells, strict=True):
            held[column] = [cell]
        return held
    if shape.preset == "dict":
        key = first.place[0]
        return _inside(data, shape, {key: _element(data, shape)[key]})
    if shape.preset == "groups":
        return _inside(data, shape, list(first.cells))
    value: Any = _value_at(_element(data, shape), first.place)
    for _ in first.place:
        value = [value]
    return _inside(data, shape, value)


def _value_at(source: Any, place: tuple[Any, ...]) -> Any:
    for one in place:
        source = source[one]
    return source


def _inside(data: Any, shape: Shape, held: Any) -> Any:
    """``held`` put back at the section's element, the elements before it empty."""
    if shape.element is None:
        return held
    return [[] for _ in range(shape.element)] + [held]


__all__ = [
    "PRESETS",
    "Level",
    "Row",
    "Shape",
    "ShapeError",
    "address",
    "cells",
    "dimensions",
    "fixture",
    "presets",
    "rows",
]
