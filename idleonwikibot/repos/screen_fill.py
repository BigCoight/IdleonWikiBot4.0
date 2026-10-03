"""The number inside a screen's fill: the expression with the game's display formatting taken off.

A screen writes a number into text through its formatting: ``"" + value``,
``CommaNotation(value)``, ``NotateNumber(value, "Small")``, and for a
multiplier ``replace("" + NotateNumber(value, "MultiplierInfo"), "#", "")``,
which writes ``1.50`` for 1.5. None of it changes the value, so a repository
that runs a fill to read its curve runs the value inside. A unit written after
the number (``+ "x"``, ``+ "%"``) is kept apart: :func:`number_and_unit`.

A fill that picks a word from a list by the upgrade's level
(``"1.0 1.2 1.4 ... 8".split(" ")[UpgradeQTY(12)] + "x"``) is a list, not a
curve: :func:`level_list` reads it.

**A fill that writes words is not unwrapped**: ``"You have: " + ...`` and a
choice between two texts stay as they are, and running them gives no number.
"""

from __future__ import annotations

import re
from typing import Any

#: The multiplier's formatting, around the value: a whole expression only.
MULTIPLIER = re.compile(r'^\w+\.replace\(""\+\w+\._customBlock_NotateNumber\((?P<value>.*),"MultiplierInfo"\),"#",""\)$')

#: Formatting blocks a fill wraps a value in; bound to hand the value back.
FORMATTING: dict[str, Any] = {
    "CommaNotation(...)": lambda value, *_: value,
    "NotateNumber(...)": lambda value, *_: value,
}


#: A unit written after the number: ``... + "x"``.
UNIT = re.compile(r'^(?P<value>.*)\+"(?P<unit>[x%])"$')

#: A word picked from a list by an upgrade's level, and the unit after it.
LIST = re.compile(r'^"(?P<words>[^"]*)"\.split\(" "\)\[0\|\w+\._customBlock_\w+\("UpgradeQTY",(?P<row>\d+),0\)\]'
                  r'(?:\+"(?P<unit>[^"]*)")?$')


def number_part(expression: str) -> str:
    """The value a fill writes, without ``"" +`` in front or a multiplier's formatting around it."""
    return number_and_unit(expression)[0]


def number_and_unit(expression: str) -> tuple[str, str]:
    """The value a fill writes and the unit it writes after it (``x``, ``%``, or nothing)."""
    plain, unit = expression.removeprefix('""+'), ""
    written = UNIT.match(plain)
    if written:
        plain, unit = written.group("value"), written.group("unit")
    found = MULTIPLIER.match(plain)
    return (found.group("value") if found else plain), unit


def level_list(expression: str) -> tuple[list[str], str, int] | None:
    """The words a list fill picks by level, its unit, and the upgrade whose level picks; or None."""
    found = LIST.match(expression)
    if found is None:
        return None
    return found.group("words").split(" "), found.group("unit") or "", int(found.group("row"))
