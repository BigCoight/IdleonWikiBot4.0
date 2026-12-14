"""The values the game's sections and code hold, typed: what a section gives and a fact stores.

A section is JSON the extract wrote; a fact's record is JSON the facts pass stores. Both are this
union all the way down, so a reader names the type it holds rather than leaving it open.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import TypeIs

from idleonwikibot.core.extract.errors import Carried

#: A value as JSON holds it: a number, text, a flag, nothing, or a list or map of these.
type Json = int | float | str | bool | None | list[Json] | dict[str, Json]
#: A value JSON can hold, read only: any sequence or mapping of these (a ``list[str]`` is one, as it is
#: not a :data:`Json`), for what a caller hands over to be written.
type JsonLike = int | float | str | bool | None | Sequence[JsonLike] | Mapping[str, JsonLike]


class NotThatShape(Carried, ValueError):
    """A game value is not the shape its reader reads: a section or record the game reshaped."""

    def __init__(self, what: str, value: Json, shape: str) -> None:
        super().__init__(f"{what} is {type(value).__name__} where {shape} is read")


def mapped(value: Json, what: str) -> dict[str, Json]:
    """``value`` as a map; ``what`` names it in the refusal.

    Raises:
        NotThatShape: If it is not one.
    """
    if isinstance(value, dict):
        return value
    raise NotThatShape(what, value, "a map")


def listed(value: Json, what: str) -> list[Json]:
    """``value`` as a list; ``what`` names it in the refusal.

    Raises:
        NotThatShape: If it is not one.
    """
    if isinstance(value, list):
        return value
    raise NotThatShape(what, value, "a list")


def records(value: Json, what: str) -> list[dict[str, Json]]:
    """``value`` as a list of maps, as a section of named records ships.

    Raises:
        NotThatShape: If it is not a list, or an entry is not a map.
    """
    return [mapped(one, f"{what}[{at}]") for at, one in enumerate(listed(value, what))]


def whole(value: Json, what: str) -> int:
    """``value`` as a whole number, read as ``int()`` reads a number or its text.

    Raises:
        NotThatShape: If it is a list, a map or nothing.
    """
    if isinstance(value, (int, float, str)):
        return int(value)
    raise NotThatShape(what, value, "a number")


def is_entry(value: object) -> TypeIs[Mapping[str, JsonLike]]:
    """Whether ``value`` is a JSON object read back (a row's field, a published curve): a mapping
    keyed by text, whose values are JSON as everything read from JSON is."""
    return _is_mapping(value) and all(isinstance(key, str) for key in value)


def _is_mapping(value: object) -> TypeIs[Mapping[object, object]]:
    return isinstance(value, Mapping)
