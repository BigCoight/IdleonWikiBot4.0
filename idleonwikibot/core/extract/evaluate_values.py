"""The JavaScript data subset's values as the game writes them: numbers in any base, escaped strings, truthiness, and string coercion."""

from __future__ import annotations

import math
import re

from idleonwikibot.core.extract.evaluated import Answer, Evaluated

_HEX = re.compile(r"^0[xX][0-9a-fA-F_]+$")


_OCT = re.compile(r"^0[oO][0-7_]+$")


_BIN = re.compile(r"^0[bB][01_]+$")


_LEGACY_OCT = re.compile(r"^0[0-7]+$")


_SIMPLE_ESCAPES = {
    "n": "\n",
    "t": "\t",
    "r": "\r",
    "b": "\b",
    "f": "\f",
    "v": "\v",
    "0": "\0",
    "\\": "\\",
    '"': '"',
    "'": "'",
    "`": "`",
    "/": "/",
    "\n": "",  # line continuation
}


def js_truthy(value: Evaluated) -> bool:
    """JavaScript truthiness, which differs from Python's for ``0.0`` and ``""``."""
    if value is None or value is False:
        return False
    if isinstance(value, (int, float)):
        return value != 0 and value == value  # NaN is falsy
    if isinstance(value, str):
        return value != ""
    return True


def unescape(raw: str) -> str:
    """Decode a JavaScript string literal body (quotes already stripped)."""
    if "\\" not in raw:
        return raw
    out: list[str] = []
    i = 0
    end = len(raw)
    while i < end:
        char = raw[i]
        if char != "\\" or i + 1 >= end:
            out.append(char)
            i += 1
            continue
        code = raw[i + 1]
        i += 2
        if code == "u":
            if i < end and raw[i] == "{":
                close = raw.index("}", i)
                out.append(chr(int(raw[i + 1 : close], 16)))
                i = close + 1
            else:
                out.append(chr(int(raw[i : i + 4], 16)))
                i += 4
        elif code == "x":
            out.append(chr(int(raw[i : i + 2], 16)))
            i += 2
        else:
            out.append(_SIMPLE_ESCAPES.get(code, code))
    return "".join(out)


def parse_number(text: str) -> int | float:
    """Parse a JavaScript numeric literal.

    Integer literals stay integers; ``1e3`` becomes a float here and is narrowed
    back to ``1000`` by :func:`extract.values.to_json`, so the exported JSON is
    stable across versions.
    """
    body = text.replace("_", "")
    if body.endswith(("n", "N")):  # BigInt
        body = body[:-1]
    if _HEX.match(body):
        return int(body, 16)
    if _OCT.match(body):
        return int(body, 8)
    if _BIN.match(body):
        return int(body, 2)
    if _LEGACY_OCT.match(body):
        return int(body, 8)
    if "." in body or "e" in body or "E" in body:
        return float(body)
    return int(body)


def _js_str(value: Evaluated) -> str:
    """Render a value the way JavaScript's ``String()`` would."""
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


# A collector is a shim standing in for an engine method such as
# `addNewMonster(name, def)`. It receives the evaluated arguments.
Collector = Answer


def js_round(value: float) -> float:
    """JavaScript's ``Math.round``: half up, ``-2.5`` to ``-2``, where Python's ``round``
    takes a half to the even number."""
    return float(math.floor(value + 0.5))

