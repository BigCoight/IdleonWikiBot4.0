"""Tokenise one formula, for a term-level view rather than a line-level one.

A rewritten rule is one long line, so a line diff can only say that it moved.
Splitting it into tokens -- names, numbers, operators, punctuation -- lets
:mod:`diff.logic` say what actually changed inside it: a term added, a
constant retuned. Self-contained on purpose: a term-level view of a *single*
rule (outside a diff, in a rule browser) would want exactly this and nothing
else in :mod:`diff.logic`.
"""

from __future__ import annotations

import re

#: One token of a formula: a quoted string, a name, a number, or a symbol.
TOKEN = re.compile(
    r'"[^"]*"'          # a quoted string
    r'|[A-Za-z_][A-Za-z0-9_.]*'   # a name, dotted paths included
    r'|\d+(?:\.\d+)?'    # a number
    r'|==|!=|<=|>=|&&|\|\||\*\*'  # operators that are two characters
    r'|\S'                # anything else, one character at a time
)

#: Tokens that carry no meaning on their own. An edit made only of these is the
#: build bracketing the same sum differently.
PUNCTUATION = frozenset("()[],")


def _tokens(body: str) -> list[str]:
    return TOKEN.findall(body)


def _render(parts: list[str]) -> str:
    """Put tokens back together the way they were written."""
    out = ""
    for part in parts:
        joined = (
            not out
            or part in ")],."
            or out[-1] in "([."
            # `Companions(31)` and `Lv0[16]`, not `Companions (31)`.
            or (part in "([" and (out[-1].isalnum() or out[-1] in "_)]"))
        )
        out += part if joined else " " + part
    return _balance(out)


def _balance(text: str) -> str:
    """Close the brackets an extracted fragment left open.

    A run of changed tokens is a slice out of the middle of an expression, so it
    routinely opens brackets it does not close. Closing them makes the fragment
    readable; dropping the unmatched closers at the front does the same.
    """
    while text[:1] in (")", "]"):
        text = text[1:].lstrip()
    stack: list[str] = []
    for char in text:
        if char in "([":
            stack.append(")" if char == "(" else "]")
        elif char in ")]" and stack and stack[-1] == char:
            stack.pop()
    return text + "".join(reversed(stack))


def _meaningful(parts: list[str]) -> list[tuple[str, int]]:
    """The tokens that carry meaning, with where each sat in the original."""
    return [
        (part, index) for index, part in enumerate(parts) if part not in PUNCTUATION
    ]


def _span(
    parts: list[str], kept: list[tuple[str, int]], start: int, end: int
) -> str:
    """The original text behind a run of meaningful tokens."""
    if start >= end:
        return ""
    return _render(parts[kept[start][1] : kept[end - 1][1] + 1])
