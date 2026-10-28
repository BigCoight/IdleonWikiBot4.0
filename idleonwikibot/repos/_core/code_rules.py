"""Searches over a game rule for the least input that reaches a value.

A repository runs a rule it asks for with :meth:`repos.base.Repository.rule`
(:class:`facts._core.rules.GameRule`); where a table states *where* something
happens rather than *how much*, it searches the rule's input for the least
value that crosses the line.
"""

from __future__ import annotations

from collections.abc import Callable

__all__ = ["least_real", "least_whole"]


def least_whole(reaches: Callable[[int], bool], low: int, high: int) -> int | None:
    """The least whole number in ``[low, high]`` that ``reaches``, or None.

    ``reaches`` must be false then true as its input grows -- a count of kills
    against a threshold -- which every rule this is used on is.
    """
    if not reaches(high):
        return None
    if reaches(low):
        return low
    while low < high:
        middle = (low + high) // 2
        if reaches(middle):
            high = middle
        else:
            low = middle + 1
    return low


def least_real(
    reaches: Callable[[float], bool], low: float, high: float, places: int = 9
) -> float | None:
    """The least number in ``[low, high]`` that ``reaches``, to ``places`` decimals, or None.

    As :func:`least_whole`, over a continuous input.
    """
    if not reaches(high):
        return None
    if reaches(low):
        return low
    step = 10.0**-places
    while high - low > step:
        middle = (low + high) / 2
        if reaches(middle):
            high = middle
        else:
            low = middle
    return round(high, places)
