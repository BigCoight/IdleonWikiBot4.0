"""Section entries that are lists of plain values, read as models so every declared section holds one."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Protocol, Self

from idleonwikibot.core.extract.game_values import Json, listed, mapped
from idleonwikibot.models._core.base import Model


class PlainValues(Model):
    """A list of plain values the game ships as one entry; built with :meth:`of`."""

    @classmethod
    def of(cls, value: Json, what: str) -> Self:
        """``value`` read as this list; ``what`` names it in the refusal.

        Raises:
            NotThatShape: If it is not a list.
            ValueError: If an entry is not this list's kind of value.
        """
        given: dict[str, Json] = {"values": listed(value, what)}
        return cls.model_validate(given)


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


class FiguresByKey(ByKey):
    """A map of numbers the game ships as one entry (``WorshipMapType``: a map to its totem)."""

    values: dict[str, int | float]


class Numbers(PlainValues):
    """A list of numbers the game ships as one entry, as numbers or their text (``HolesInfo`` building order)."""

    values: list[float]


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
