"""The units the game writes its numbers in: a field says its unit by its type, and a value moves to another
unit only through the conversion the type names, never through a bare ``/ 100`` or ``* 100`` in a repository,
model or subject.
"""

from __future__ import annotations

import math
from typing import Annotated

from pydantic import PlainSerializer, PlainValidator


class Percent(float):
    """A figure the game writes as a percent: ``25`` is one in four (a bucket panel's ``25%``).

    A field typed :data:`PercentFigure` holds the game's figure as one; :attr:`fraction` is the one way to the 0-to-1 chance a
    draw is written in, and :meth:`of_fraction` the way back.
    """

    @property
    def fraction(self) -> float:
        """The percent as a fraction from 0 to 1: ``25`` becomes ``0.25``."""
        return Percent.to_fraction(self)

    @staticmethod
    def to_fraction(percent: float) -> float:
        """A percent as a fraction from 0 to 1: ``25`` becomes ``0.25``, the form a draw's chance takes."""
        return percent / 100

    @staticmethod
    def to_factor(percent: float) -> float:
        """A percent as the multiplier it adds to: ``25`` becomes ``1.25``, the game's ``}`` (``1 + bonus / 100``)."""
        return 1 + percent / 100

    @staticmethod
    def of_fraction(fraction: float) -> float:
        """A fraction from 0 to 1 written as the game's percent: ``0.25`` becomes ``25``."""
        return fraction * 100

    @staticmethod
    def floored(percent: float) -> float:
        """A percent as a screen prints it when it floors to hundredths: ``0.2857`` becomes ``0.28``
        (``Math.floor(x * 1e4) / 100`` of a fraction ``x``), where rounding would give ``0.29``."""
        return math.floor(percent * 100) / 100


class Milliseconds(float):
    """A time the game writes in milliseconds (a timer's delay)."""

    @staticmethod
    def to_seconds(milliseconds: float) -> float:
        """Milliseconds as seconds: ``15000`` becomes ``15``."""
        return milliseconds / 1000


def _percent(value: object) -> Percent:
    """A percent the game writes as a number or its text."""
    if isinstance(value, (str, int, float)) and not isinstance(value, bool):
        return Percent(float(value))
    raise ValueError(f"{value!r} is not a percent")


#: A field holding a figure the game writes as a percent: read as a :class:`Percent`, published as the number.
PercentFigure = Annotated[Percent, PlainValidator(_percent), PlainSerializer(float)]
