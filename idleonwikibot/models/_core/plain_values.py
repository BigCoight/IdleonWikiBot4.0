"""Section entries that are lists of plain values, read as models so every declared section holds one."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Protocol, Self, runtime_checkable

from pydantic import TypeAdapter

from idleonwikibot.core.extract.game_values import Json, NotThatShape, listed, mapped
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.models._core.types import (
    Count,
    DisplayText,
    Flag,
    MaybeNumeric,
    Numeric,
)


class PlainValues(Model):
    """A list of plain values the game ships as one entry; built with :meth:`of`."""

    @classmethod
    def of(cls, value: Json, what: str) -> Self:
        """``value`` read as this list; ``what`` names it in the refusal.

        Raises:
            NotThatShape: If it is not a list.
            ValueError: If an entry is not this list's kind of value.
        """
        rows = listed(value, what)
        given: dict[str, Json] = {"values": rows}
        built = cls.model_validate(given)
        if isinstance(rows, Recorded):
            recorded: dict[str, object] = {"values": rows.recording(field_value(built, "values"))}
            return built.model_copy(update=recorded)
        return built


@runtime_checkable
class Recorded(Protocol):
    """A list a coverage run records the reads of (`core/coverage/column_reads.py`): a plain-value model built
    from it is read through it, so a read of ``values[2]`` is a read of the game's column 2."""

    def recording(self, values: object) -> object: ...


class Texts(PlainValues):
    """A list of text the game ships as one entry (``ClassNames``)."""

    values: list[str]


class Figures(PlainValues):
    """A list of numbers the game ships as one entry, each whole or not as it ships (``DungMobs`` rows)."""

    values: list[int | float]


class TextRows(PlainValues):
    """A list of rows of text the game ships as one entry (an anvil recipe's ingredient pairs)."""

    values: list[list[str]]


class FigureRows(PlainValues):
    """A list of rows of numbers the game ships as one entry, each whole or not as it ships (``CogMatrices`` offsets)."""

    values: list[list[int | float]]


class ByKey(PlainValues):
    """A map of plain values the game ships as one entry; built with :meth:`of`."""

    @classmethod
    def of(cls, value: Json, what: str) -> Self:
        """``value`` read as this map; ``what`` names it in the refusal.

        Raises:
            NotThatShape: If it is not a map.
            ValueError: If a value is not this map's kind of value.
        """
        given: dict[str, Json] = {"values": mapped(value, what)}
        return cls.model_validate(given)


class TextsByKey(ByKey):
    """A map of text the game ships as one entry (``CogMapKeys``: a letter to its label)."""

    values: dict[str, str]


#: One plain value of a record: text, a number, a flag or nothing.
type Plain = str | int | float | bool | None


class Single(PlainValues):
    """One plain value the game ships as a whole section (``get_platformName``: ``"HTML5"``)."""

    values: Plain

    @classmethod
    def of(cls, value: Json, what: str) -> Self:
        """``value`` read as one plain value; ``what`` names it in the refusal.

        Raises:
            NotThatShape: If it is a list or a map.
        """
        if isinstance(value, list | dict):
            raise NotThatShape(what, value, "one plain value")
        given: dict[str, Json] = {"values": value}
        return cls.model_validate(given)


class Record(ByKey):
    """A map of plain values of any kind the game ships as one entry (a code grant, an attack move)."""

    values: dict[str, Plain]


class Entry(ByKey):
    """A map of plain values, and lists of them, the game ships as one entry (a monster's definition)."""

    values: dict[str, Plain | list[Plain]]


class Document(ByKey):
    """A map the game ships as one entry whose values nest (an item's definition), each value as it ships;
    a model of the layer below reads it."""

    values: dict[str, Json]


class GameTexts(PlainValues):
    """A list of names the game ships as one entry, each read as :class:`~idleonwikibot.models._core.types.GameText`
    (``ClassNames``): ``str(name)`` is the spaced name, :func:`~idleonwikibot.models._core.types.shipped` the game's."""

    values: list[DisplayText]


class PlainRows(PlainValues):
    """A list of rows the game ships as one entry whose values are text or numbers as they come
    (``SceneTransitions``: a map number and a scene name)."""

    values: list[list[Plain]]


class GameTextsByKey(ByKey):
    """A map of the game's text shipped as one entry, each value read as :class:`~idleonwikibot.models._core.types.GameText`
    (``CogMapKeys``: a letter to its label, spaced)."""

    values: dict[str, DisplayText]


class FiguresByKey(ByKey):
    """A map of numbers the game ships as one entry (``WorshipMapType``: a map to its totem)."""

    values: dict[str, int | float]


class Wholes(PlainValues):
    """A list of whole numbers the game ships as one entry, as numbers or their text (``AlchemyVialQTYreq``)."""

    values: list[Count]


class Numbers(PlainValues):
    """A list of numbers the game ships as one entry, as numbers or their text (``HolesInfo`` building order)."""

    values: list[float]


class Shipped(PlainValues):
    """A section whole, any shape, as the game ships it: for a reader that walks sections named in data (the
    text-mark readouts). A repository reading a section of its own declares that section's model instead."""

    values: Json

    @classmethod
    def of(cls, value: Json, what: str) -> Self:
        """``value`` held as it ships; ``what`` is not needed, as nothing is refused."""
        given: dict[str, Json] = {"values": value}
        return cls.model_validate(given)


class HoldsValues[V](Protocol):
    """A plain-value model: what it holds, as :attr:`values`."""

    @property
    def values(self) -> V: ...


def values_of[V](rows: Mapping[int, HoldsValues[V]]) -> list[V]:
    """Each row's values, in the section's order (a declared section of plain values, read as lists)."""
    return [one.values for one in rows.values()]


def values_by_position[V](rows: Mapping[int, HoldsValues[V]]) -> dict[int, V]:
    """Each row's values by its position in the section: an entry the game did not ship stays absent."""
    return {at: one.values for at, one in rows.items()}


_NUMBER: TypeAdapter[float] = TypeAdapter(Numeric)
_WHOLE: TypeAdapter[int] = TypeAdapter(Count)
_FLAG: TypeAdapter[bool] = TypeAdapter(Flag)
_MAYBE_NUMBER: TypeAdapter[float | None] = TypeAdapter(MaybeNumeric)


def number_of(value: Plain) -> float:
    """``value`` as a :data:`~idleonwikibot.models._core.types.Numeric` field reads it: the game's number, or its text.

    Raises:
        ValueError: If it is not a number.
    """
    return _NUMBER.validate_python(value)


def whole_of(value: Plain) -> int:
    """``value`` as a :data:`~idleonwikibot.models._core.types.Count` field reads it.

    Raises:
        ValueError: If it is not a whole number.
    """
    return _WHOLE.validate_python(value)


def flag_of(value: Plain) -> bool:
    """``value`` as a :data:`~idleonwikibot.models._core.types.Flag` field reads it: ``0`` or ``1``, as a number or text.

    Raises:
        ValueError: If it is neither.
    """
    return _FLAG.validate_python(value)


def number_or_none(value: Plain) -> float | None:
    """``value`` as a ``Numeric | None`` field reads it: nothing stays nothing, anything else is :func:`number_of`."""
    return None if value is None else number_of(value)


def whole_or_none(value: Plain) -> int | None:
    """``value`` as a ``Count | None`` field reads it: nothing stays nothing, anything else is :func:`whole_of`."""
    return None if value is None else whole_of(value)


def maybe_number_of(value: Plain) -> float | None:
    """``value`` as a :data:`~idleonwikibot.models._core.types.MaybeNumeric` field reads it: the game's blank
    words and nothing are nothing, anything else a number."""
    return _MAYBE_NUMBER.validate_python(value)


def numbers_of(values: Sequence[Plain]) -> list[float]:
    """Each of ``values`` as :func:`number_of` reads it."""
    return [number_of(one) for one in values]


def wholes_of(values: Sequence[Plain]) -> list[int]:
    """Each of ``values`` as :func:`whole_of` reads it."""
    return [whole_of(one) for one in values]
