"""Sums of the series the game's prices follow."""

from __future__ import annotations

from fractions import Fraction


def geometric(first: Fraction, ratio: Fraction, count: int) -> Fraction:
    """``first * ratio**level`` summed over levels 0 to ``count - 1``."""
    if count <= 0:
        return Fraction(0)
    if ratio == 1:
        return first * count
    return first * (ratio**count - 1) / (ratio - 1)
