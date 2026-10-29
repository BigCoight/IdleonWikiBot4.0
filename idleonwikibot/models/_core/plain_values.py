"""Section entries that are lists of plain values, read as models so every declared section holds one."""

from __future__ import annotations

from typing import Self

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


class FiguresByKey(ByKey):
    """A map of numbers the game ships as one entry (``WorshipMapType``: a map to its totem)."""

    values: dict[str, int | float]


class Numbers(PlainValues):
    """A list of numbers the game ships as one entry, as numbers or their text (``HolesInfo`` building order)."""

    values: list[float]
