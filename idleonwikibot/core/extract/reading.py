"""The code each of a fact's values was read from, kept while the fact is traced.

A shape knows its spans: its holes are the nodes it matched. A reader written by
hand returns only values. **Inside :func:`reading`, the shared helpers log the
node behind each value they return** -- :func:`~core.extract.code_literals.literal`,
:func:`~core.extract.code_literals.text_of`,
:func:`~core.extract.code_literals.matches`,
:func:`~core.extract.code_literals.branch_value` and the outermost
:meth:`~core.extract.evaluate.Evaluator.evaluate`, and with them every helper
built on those -- and :func:`placed` gives each value of the record every
logged span that gave an equal value.

**A value is placed by equality, never by guess.** A value that several logged
spans gave keeps all of them, and is said to be ambiguous; one is never picked.
A number is also placed where the code that wrote it was logged as text.
A value no helper gave -- computed by the reader, or read by a regex -- has no
span.

Outside :func:`reading` nothing is logged, so the facts pass reads as it always
has.
"""

from __future__ import annotations

import math
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any, Protocol

from tree_sitter import Node

#: A span of the bundle, as byte offsets.
Span = tuple[int, int]

#: What ends the path of a mapping's key.
KEY = " (key)"


class Spanned(Protocol):
    """A canonical node: the span it was built from."""

    @property
    def start(self) -> int: ...

    @property
    def end(self) -> int: ...


@dataclass(slots=True)
class Reading:
    """What the helpers logged during one read."""

    #: Each value a helper gave, with the span of the node it gave it from.
    logged: list[tuple[Span, Any]] = field(default_factory=list)
    #: How deep the evaluator is: only the outermost evaluation is logged, as
    #: the value is the whole expression's.
    evaluating: int = 0


@dataclass(frozen=True, slots=True)
class Placed:
    """One value of a record and the spans that gave it."""

    #: Where the value sits in the record: keys and indexes joined by ``.``;
    #: a mapping's key is the path to its value, ending ``(key)``.
    path: str
    value: Any
    spans: tuple[Span, ...]


#: The read being traced, or None outside :func:`reading`.
_current: Reading | None = None


@contextmanager
def reading() -> Iterator[Reading]:
    """Log what the helpers read until the block ends."""
    global _current
    outer = _current
    _current = Reading()
    try:
        yield _current
    finally:
        _current = outer


def current() -> Reading | None:
    """The read being traced, or None outside :func:`reading`."""
    return _current


def log(node: Node | Spanned, value: Any) -> None:
    """Log that ``node``, of the syntax tree or the canonical one, gave
    ``value``: each scalar in it, where ``value`` is a list or a mapping.
    Nothing outside :func:`reading`."""
    if _current is None:
        return
    span = (node.start_byte, node.end_byte) if isinstance(node, Node) else (node.start, node.end)
    _current.logged.extend((span, one) for one in _scalars(value))


def placed(record: Any, logged: list[tuple[Span, Any]]) -> list[Placed]:
    """Every value of ``record`` with each logged span that gave an equal value,
    in the record's order."""
    index: dict[tuple[str, Any], dict[Span, None]] = {}
    for span, value in logged:
        key = _key(value)
        if key is not None:
            index.setdefault(key, {})[span] = None
        # Code read as written and then as a number: ``"132"`` gave 132.
        number = _number_text(value)
        if number is not None:
            index.setdefault(("number", number), {})[span] = None
    found: list[Placed] = []
    for path, value in _leaves(record, ""):
        key = _key(value)
        spans = tuple(index.get(key, {})) if key is not None else ()
        found.append(Placed(path, value, spans))
    return found


def _key(value: Any) -> tuple[str, Any] | None:
    """What a value is matched on: a number by its value, whatever its type, and
    a string by its text. A boolean or a NaN matches nothing."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int | float):
        number = float(value)
        return None if math.isnan(number) else ("number", number)
    if isinstance(value, str):
        return ("text", value)
    return None


def _number_text(value: Any) -> float | None:
    """The number a logged text writes, a whole or decimal number alone; None for any other."""
    if not isinstance(value, str) or not value:
        return None
    whole, dot, part = value.removeprefix("-").partition(".")
    if not ((whole.isdigit() and (not dot or part.isdigit())) or (whole == "" and dot and part.isdigit())):
        return None
    return float(value)


def _scalars(value: Any) -> Iterator[Any]:
    if isinstance(value, dict):
        for key, one in value.items():
            yield key
            yield from _scalars(one)
    elif isinstance(value, list | tuple):
        for one in value:
            yield from _scalars(one)
    elif _key(value) is not None:
        yield value


def _leaves(value: Any, path: str) -> Iterator[tuple[str, Any]]:
    if isinstance(value, dict):
        for key, one in value.items():
            inner = f"{path}.{key}" if path else str(key)
            yield inner + KEY, key
            yield from _leaves(one, inner)
    elif isinstance(value, list | tuple):
        for at, one in enumerate(value):
            yield from _leaves(one, f"{path}.{at}" if path else str(at))
    elif _key(value) is not None:
        yield path, value
