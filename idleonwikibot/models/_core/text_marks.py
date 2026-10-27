"""The marks in the game's bonus text where the running game writes a value.

A bonus's text carries a mark the game fills: ``{`` the value, ``}`` the multiplier
``1 + value / 100``. The mark's neighbour says what the number is: ``+{ Damage`` a plain
amount, ``+{% Damage`` a percentage, ``}x Damage`` a multiplier. A page that prints *15* where
the game means *15%* has published a wrong number, so the unit is read, never assumed.
"""

from __future__ import annotations

import re
from enum import StrEnum
from typing import NamedTuple


class Unit(StrEnum):
    """What a bonus's mark stands for."""

    FLAT = "flat"
    PERCENT = "percent"
    MULTIPLIER = "multiplier"


class Marked(NamedTuple):
    """A bonus's text with its leading mark read: what the bonus does, and its unit."""

    said: str
    unit: Unit


#: A leading mark, its unit, then what the bonus does.
_LEADING = re.compile(r"^\+?(?P<mark>[{}])(?P<unit>[%x])?\s*(?P<said>\S.*)$")
_UNITS = {None: Unit.FLAT, "%": Unit.PERCENT, "x": Unit.MULTIPLIER}


def leading_mark(text: str) -> Marked:
    """What a bonus does and its unit, from text that opens with its mark (``+{% Total Damage``).

    Raises:
        ValueError: The text has no leading mark, or a mark and unit that disagree (``}`` is a
            multiplier and ``x`` follows only it), which would reach a page with its mark unfilled.
    """
    found = _LEADING.match(text)
    if found is None or (found["mark"] == "}") != (found["unit"] == "x"):
        raise ValueError(f"a bonus text with no leading mark this reader knows: {text!r}")
    return Marked(found["said"].strip(), _UNITS[found["unit"]])


class Reworded(NamedTuple):
    """What a rewording of a bonus's text changed: what it did and its unit, each None where the
    rewording kept it."""

    said: str | None
    unit: Unit | None


def reworded(before: str, after: str) -> Reworded:
    """What a bonus's earlier text said that its later text does not, read through its leading mark."""
    old, new = leading_mark(before), leading_mark(after)
    return Reworded(old.said if old.said != new.said else None, old.unit if old.unit != new.unit else None)
