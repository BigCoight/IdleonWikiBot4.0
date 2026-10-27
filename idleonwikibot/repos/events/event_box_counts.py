"""Sets of box counts, for the "boxes opened" bands a box's outcomes depend on.

A box raises its counter before it rolls, so the count an outcome's tests read
is the number of boxes opened *including* this one: the first box reads 1.
A set is a sorted list of half-open spans ``(low, high)`` of whole counts, with
``high`` None for no upper end; the empty list is the empty set. Every span
starts at 1 or later.
"""

from __future__ import annotations

import math

from idleonwikibot.models.account.guild_bonuses.roll_outcome import AccountTest

#: A half-open span of whole counts; ``None`` as the end is unbounded.
Span = tuple[int, int | None]

#: Every count a box can read.
EVERY: list[Span] = [(1, None)]


def of_test(test: AccountTest) -> list[Span]:
    """The counts a test on the counter holds for.

    Raises:
        ValueError: For ``==`` or ``!=`` against a value that is not whole,
            which no count can meet and which the game never writes.
    """
    value = float(test.value)
    comparison = str(test.comparison)
    if comparison == ">=":
        return _clamped([(math.ceil(value), None)])
    if comparison == ">":
        return _clamped([(math.floor(value) + 1, None)])
    if comparison == "<":
        return _clamped([(1, math.ceil(value))])
    if comparison == "<=":
        return _clamped([(1, math.floor(value) + 1)])
    if not value.is_integer():
        raise ValueError(f"a count compared {comparison} {test.value}")
    whole = int(value)
    if comparison == "==":
        return _clamped([(whole, whole + 1)])
    return _clamped([(1, whole), (whole + 1, None)])


def intersect(first: list[Span], second: list[Span]) -> list[Span]:
    """The counts in both."""
    out: list[Span] = []
    for low_a, high_a in first:
        for low_b, high_b in second:
            low = max(low_a, low_b)
            high = _lesser(high_a, high_b)
            if high is None or low < high:
                out.append((low, high))
    return _normal(out)


def subtract(first: list[Span], second: list[Span]) -> list[Span]:
    """The counts in ``first`` and not in ``second``."""
    remaining = first
    for low, high in second:
        outside: list[Span] = [(1, low)] + ([(high, None)] if high is not None else [])
        remaining = intersect(remaining, _clamped(outside))
    return remaining


def union(first: list[Span], second: list[Span]) -> list[Span]:
    """The counts in either."""
    return _normal([*first, *second])


def _lesser(first: int | None, second: int | None) -> int | None:
    if first is None:
        return second
    if second is None:
        return first
    return min(first, second)


def _clamped(spans: list[Span]) -> list[Span]:
    """``spans`` with nothing below 1 and no empty span."""
    out: list[Span] = []
    for low, high in spans:
        low = max(low, 1)
        if high is None or low < high:
            out.append((low, high))
    return _normal(out)


def _normal(spans: list[Span]) -> list[Span]:
    """Sorted, with overlapping and touching spans joined."""
    ordered = sorted(spans, key=lambda span: span[0])
    out: list[Span] = []
    for low, high in ordered:
        if out:
            last_low, last_high = out[-1]
            if last_high is None or low <= last_high:
                joined = None if last_high is None or high is None else max(last_high, high)
                out[-1] = (last_low, joined)
                continue
        out.append((low, high))
    return out
