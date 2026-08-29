"""Read the statements of a rendered rule page.

The page's language is Python-shaped: four-space blocks, ``if``/``elif``/``else``,
``for x in range(n)``, ``break``, ``return``, and assignment with ``=`` or one of
the augmenting operators. :mod:`core.tools.checks.value_page` already parses one expression
of it; this reads the lines around them.

**Still written independently of the renderer**, for the reason
:mod:`core.tools.checks.value_page` gives: a parser sharing the renderer's helpers agrees
with its mistakes. Nothing here imports :mod:`logic`.

The counted loop is desugared into the same general loop the bundle's ``for``
becomes -- a setup, a condition, a step and a body. Both sides then produce one
shape, and the runner has one thing to run rather than two that have to agree.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.tools.checks.statements import AUGMENTED, Block, Statement
from idleonwikibot.core.tools.checks.value_page import Unsupported, parse, tokenise

#: An annotation is the page telling a reader what a number means --
#: ``CustomLists.HolesInfo[33 = Bravery]``. It is not part of the expression and
#: the bundle has nothing matching it, so it comes off before parsing.
LABEL = re.compile(r'(?<=[\[(,])\s*(-?\d+(?:\.\d+)?|"[^"]*")\s*=\s*[^,)\]]*')

#: The span note Task 29 writes after a loop header -- ``# walks
#: save.ChestOrder[9..17]``. It says which slots the loop reaches, which is a
#: reader's question and not part of the statement; left on, it stops the
#: header ending in the colon this reads it by. `#` occurs nowhere else in the
#: 1,070 rendered rules, so finding one is unambiguous.
NOTE = " # "

#: How many spaces one block is indented by, in every page this renders.
INDENT = 4

#: The loop variable the page uses when the body never mentions it.
ANONYMOUS = "_"


def strip_labels(text: str) -> str:
    """The page's own wording, with the reader's annotations taken back off."""
    return LABEL.sub(lambda one: one.group(1), text)


def read(formula: str) -> Block:
    """Every statement of a rendered rule.

    Raises:
        Unsupported: On anything this was not taught, naming it. A rule that
            cannot be read is reported unchecked; guessing at a line would put a
            comparison's name on something that was never compared.
    """
    lines = [
        (len(line) - len(line.lstrip(" ")), line.partition(NOTE)[0].strip())
        for line in strip_labels(formula).splitlines()
        if line.strip()
    ]
    block, rest = _block(lines, 0)
    if rest:
        raise Unsupported(f"unexpected indent at {rest[0][1][:40]!r}")
    return block


def _block(lines: list[tuple[int, str]], depth: int) -> tuple[Block, list[tuple[int, str]]]:
    """Every statement at one indent, and whatever follows the block."""
    found: list[Statement] = []
    while lines and lines[0][0] == depth:
        (_, text), lines = lines[0], lines[1:]
        if text.startswith(("elif ", "else:", "else")) and found and found[-1][0] == "if":
            found[-1], lines = _extend(found[-1], text, lines, depth)
            continue
        statement, lines = _one(text, lines, depth)
        found.append(statement)
    return found, lines


def _one(
    text: str, lines: list[tuple[int, str]], depth: int
) -> tuple[Statement, list[tuple[int, str]]]:
    if text.startswith("if "):
        body, lines = _block(lines, depth + INDENT)
        return ("if", [(parse(_condition(text, "if")), body)], []), lines
    if text.startswith("for "):
        return _for(text, lines, depth)
    if text.startswith("while "):
        return _while(text, lines, depth)
    if text == "break":
        return ("break",), lines
    if text.startswith("return"):
        rest = text[len("return") :].strip()
        return ("return", parse(rest) if rest else None), lines
    return _assignment(text), lines


def _extend(
    statement: Statement, text: str, lines: list[tuple[int, str]], depth: int
) -> tuple[Statement, list[tuple[int, str]]]:
    """Attach an ``elif`` or ``else`` to the ``if`` it belongs to."""
    body, lines = _block(lines, depth + INDENT)
    if text.startswith("elif "):
        arms = [*statement[1], (parse(_condition(text, "elif")), body)]
        return ("if", arms, statement[2]), lines
    return ("if", statement[1], body), lines


def _condition(text: str, keyword: str) -> str:
    rest = text[len(keyword) :].strip()
    if not rest.endswith(":"):
        raise Unsupported(f"{keyword} without a colon")
    return rest[:-1].strip()


def _for(
    text: str, lines: list[tuple[int, str]], depth: int
) -> tuple[Statement, list[tuple[int, str]]]:
    """``for x in range(n):`` as a setup, a condition, a step and a body.

    Only the counted form. The 39 rules whose loop the renderer could not put in
    this shape are left for the task that teaches it to; reading them here would
    mean inventing a bound, which is the one thing a loop must not have invented.
    """
    head, _, rest = text.partition(" in ")
    name = head[len("for ") :].strip()
    if not rest.startswith("range(") or not rest.endswith("):"):
        raise Unsupported("a loop that is not over a range")
    if not name.isidentifier():
        raise Unsupported(f"loop variable {name!r}")
    count = parse(rest[len("range(") : -len("):")])
    body, lines = _block(lines, depth + INDENT)
    variable: Any = ("name", name)
    setup = [("assign", variable, "=", ("number", 0.0))]
    condition = ("compare", "<", variable, count)
    step = [("assign", variable, "=", ("arith", "+", variable, ("number", 1.0)))]
    return ("loop", setup, condition, step, body), lines


def _while(
    text: str, lines: list[tuple[int, str]], depth: int
) -> tuple[Statement, list[tuple[int, str]]]:
    """``while cond:`` as the same setup/condition/step/body the bundle gives.

    The counted loop is sugar over this one; a loop the renderer could not
    count states its bound as a condition instead. **No construct is added to
    the runner** -- ``("loop", …)`` is what a ``for … in range`` already
    becomes, with nothing to set up and nothing to step.
    """
    condition = parse(_condition(text, "while"))
    body, lines = _block(lines, depth + INDENT)
    return ("loop", [], condition, [], body), lines


def _assignment(text: str) -> Statement:
    """``a.b[c] = d`` and its augmenting forms, or a line evaluated for effect."""
    tokens = tokenise(text)
    depth = 0
    for at, token in enumerate(tokens):
        if token in "([":
            depth += 1
        elif token in ")]":
            depth -= 1
        elif depth == 0 and (token == "=" or token in AUGMENTED):
            target = parse("".join(_spaced(tokens[:at])))
            if target[0] not in ("name", "member", "index"):
                raise Unsupported(f"cannot assign to {target[0]}")
            return ("assign", target, token, parse("".join(_spaced(tokens[at + 1 :]))))
    return ("do", parse(text))


def _spaced(tokens: list[str]) -> list[str]:
    """Tokens back into text, with the spaces the parser needs between words.

    ``not in`` and ``is not set`` are two and three words; joined without gaps
    they read as one identifier and the parser refuses them.
    """
    return [
        token + (" " if token.isalpha() else "")
        for token in tokens
    ]
