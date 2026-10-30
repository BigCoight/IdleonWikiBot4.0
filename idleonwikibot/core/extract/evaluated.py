"""What the data evaluator works with: a value of the game's code as it runs."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Protocol


class HostValue:
    """A value the evaluator carries without reading inside it: a stand-in the caller or the evaluator
    makes (a map under construction, a builder chain, a save slot not yet read, a term bound as the
    player's state). A subclass answers what it supports; anything else is refused where it is read."""


class Answer(Protocol):
    """A call that answers with a value: an engine method's stand-in, or a logic block bound by a caller."""

    def __call__(self, *arguments: Evaluated) -> Evaluated: ...


#: A value the evaluator reads or works out: what JSON holds, a stand-in, or a call that answers one. Lists
#: and maps are read as sequences and mappings, so every ``Json`` value is one; the evaluator narrows to
#: ``list`` or ``dict`` where it changes one. A map a caller binds may be keyed by numbers.
type Evaluated = (
    int | float | str | bool | None | Sequence[Evaluated] | Mapping[str, Evaluated] | Mapping[int, Evaluated] | HostValue | Answer
)


class Chained(HostValue):
    """A stand-in that answers every method called on it (a fluent builder): ``js_call`` gives what the
    call returns."""

    def js_call(self, method: str, args: list[Evaluated]) -> Evaluated:
        raise NotImplementedError


def _name(value: Evaluated) -> str:
    return type(value).__name__


def text(value: Evaluated) -> str:
    """A text operand.

    Raises:
        TypeError: As Python words it, where it is not text.
    """
    if isinstance(value, str):
        return value
    raise TypeError(f"must be str, not {_name(value)}")


def index(value: Evaluated) -> int | None:
    """A slice bound: a whole number or nothing.

    Raises:
        TypeError: As Python words it, for anything else.
    """
    if value is None or isinstance(value, int):
        return value
    raise TypeError("slice indices must be integers or None or have an __index__ method")


def length(value: Evaluated) -> int:
    """``len(value)`` for text, a list or a map.

    Raises:
        TypeError: As Python words it, for anything else.
    """
    if isinstance(value, (str, list, dict)):
        return len(value)
    raise TypeError(f"object of type '{_name(value)}' has no len()")
