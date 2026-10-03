"""The number inside a screen's fill: the expression with the game's display formatting taken off.

A screen writes a number into text through its formatting: ``"" + value``,
``CommaNotation(value)``, ``NotateNumber(value, "Small")``, and for a
multiplier ``replace("" + NotateNumber(value, "MultiplierInfo"), "#", "")``,
which writes ``1.50`` for 1.5. None of it changes the value, so a repository
that runs a fill to read its curve runs the value inside.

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


def number_part(expression: str) -> str:
    """The value a fill writes, without ``"" +`` in front or a multiplier's formatting around it."""
    plain = expression.removeprefix('""+')
    found = MULTIPLIER.match(plain)
    return found.group("value") if found else plain
