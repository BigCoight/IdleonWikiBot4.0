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

#: One token of a formula: a quoted string, a span, a name, a number, or a
#: symbol. **The span alternative comes before the number one**, or `9..17`
#: lexes as `9`, `.`, `.`, `17` -- four tokens for one thing a reader reads as
#: one, and a retuned span then reports as three separate edits.
TOKEN = re.compile(
    r'"[^"]*"'          # a quoted string
    r'|\d+\.\.\d+'       # a resolved span of slots
    r'|[A-Za-z_][A-Za-z0-9_.]*'   # a name, dotted paths included
    r'|\d+(?:\.\d+)?'    # a number
    r'|==|!=|<=|>=|&&|\|\||\*\*'  # operators that are two characters
    r'|\S'                # anything else, one character at a time
)

#: Tokens that carry no meaning on their own. An edit made only of these is the
#: build bracketing the same sum differently.
PUNCTUATION = frozenset("()[],")


def tokenize(body: str) -> list[str]:
    """A body's tokens, in the order it was written."""
    return TOKEN.findall(body)


_tokens = tokenize


#: Where a `-` signs the number after it rather than subtracting from what came
#: before. The tokeniser splits the two, and a fragment then reads
#: `getbonus2(1, 238, - 1)`, which is a third argument and a stray minus rather
#: than the negative one the build wrote.
SIGNS_A_NUMBER = frozenset("([,+-*/%<>=") | {""}


def spaced_tokens(parts: list[str]) -> str:
    """Put tokens back together the way they were written."""
    out = ""
    signing = False
    for part in parts:
        joined = (
            not out
            or signing
            or part in ")],."
            or out[-1] in "([."
            # `Companions(31)` and `Lv0[16]`, not `Companions (31)`.
            or (part in "([" and (out[-1].isalnum() or out[-1] in "_)]"))
        )
        out += part if joined else " " + part
        signing = part == "-" and (out[:-1].rstrip()[-1:] in SIGNS_A_NUMBER)
    return out


_render = spaced_tokens


def balanced(text: str) -> bool:
    """Whether every bracket in a fragment closes, and none closes too early.

    This is the whole test for whether a fragment is a term. A run of changed
    tokens is a slice out of the middle of an expression, and where the rule is
    a procedure rather than a formula the slice routinely cuts an expression in
    half: `RoyalG("StatueBon", 2, 0) / 100) * (1 +)` is what that looks like.
    Bracket balance catches every one of them, needs no parse tree, and is
    exact -- which is why it is preferred to anything cleverer.

    Earlier this module closed such brackets by appending the missing closers.
    That made a broken slice *look* like a term, which is the failure the check
    exists to stop; the closers that are genuinely there are taken by
    :func:`span_text` instead, and the ones that are not are now a finding.
    """
    depth = 0
    for char in text:
        if char in "([":
            depth += 1
        elif char in ")]":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def meaningful(parts: list[str]) -> list[tuple[str, int]]:
    """The tokens that carry meaning, with where each sat in the original."""
    return [
        (part, index) for index, part in enumerate(parts) if part not in PUNCTUATION
    ]


def _depth(parts: list[str]) -> int:
    return sum(1 for p in parts if p in "([") - sum(1 for p in parts if p in ")]")


def span_text(
    parts: list[str], kept: list[tuple[str, int]], start: int, end: int
) -> str:
    """The original text behind a run of meaningful tokens.

    The run is bounded by meaningful tokens, so a closing bracket that belongs
    to the fragment but sits after its last one -- the `)` of
    `* max(0.2, 1 - Companions(57) / 100)` -- falls outside it. Those are taken
    in, because they really are there in the build's own text. Closers that are
    *not* adjacent are left alone: a fragment missing one of those is a slice
    through the middle of an expression, and :func:`balanced` is what says so.
    """
    if start >= end:
        return ""
    first, last = kept[start][1], kept[end - 1][1]
    while (
        _depth(parts[first : last + 1]) > 0
        and last + 1 < len(parts)
        and parts[last + 1] in ")]"
    ):
        last += 1
    return _render(parts[first : last + 1])


class TokenCursor:
    """A cursor over a list of tokens: the tokens, and the position it has read to."""

    def __init__(self, tokens: list[str]) -> None:
        self.tokens: list[str] = tokens
        self.at: int = 0
