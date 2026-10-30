"""The units the game writes its numbers in, and the one named conversion between each pair.

A number's unit lives in its type: a field holding a percent says so, and a value moves to another
unit only through the conversion here, never through a bare ``/ 100`` or ``* 100`` in a repository,
model or subject.
"""

from __future__ import annotations


class Percent:
    """A chance the game writes as a percent: ``25`` is one in four (a bucket panel's ``25%``)."""

    @staticmethod
    def to_fraction(percent: float) -> float:
        """The percent as a fraction from 0 to 1: ``25`` becomes ``0.25``, the form a draw's chance takes."""
        return percent / 100

    @staticmethod
    def of_fraction(fraction: float) -> float:
        """A fraction from 0 to 1 written as the game's percent: ``0.25`` becomes ``25``."""
        return fraction * 100
