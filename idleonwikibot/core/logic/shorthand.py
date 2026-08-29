"""Write a statement the short way, once its meaning is settled.

Where :mod:`logic.simplify` removes scaffolding the compiler put in, these three
passes leave every statement saying exactly what it said and only change how it
is spelled:

- ``X = (X + 1)`` becomes ``X += 1``
- ``X = (a * b)`` loses brackets that wrap the whole right-hand side
- an ``else:`` holding nothing but an ``if`` becomes ``elif``

All three are provable rewrites rather than judgements, and each has a trap that
a looser version walks straight into.

**The left side must equal the leading term exactly, as text.** The corpus holds
``r = r[("" + …)] + 1`` and ``cache.DNSM.ResearchExpIndi =
cache.DNSM.ResearchExpIndi2 * …``; a prefix match calls the first ``r += 1``,
which is a different rule. 13 lines are near-misses of that shape.

**Precedence decides where the leading term ends.** ``X = X * 2 + 1`` splits at
the ``+``, not the ``*``, so its leading term is ``X * 2`` and it is not
augmented -- writing ``X *= 2 + 1`` would multiply by three where the game adds
one.

**``-`` and ``/`` do not commute.** ``X = X - a - b`` is ``X - (a + b)``, not
``X - (a - b)``, so those two only fire when there is a single operator at the
top level. ``X = (expr - X)`` never fires at all. Neither shape occurs in 1.19,
which is why both are pinned by tests rather than trusted to the corpus.

**Only a bracket that provably wraps the whole right-hand side is removed**
(decision 60). Nothing here reasons about precedence to drop a bracket, because
``(a+b)*c`` and ``a+b*c`` are different sums and this project already learned
what happens when brackets are treated as noise: 421 false diffs hiding 13 real
ones.
"""

from __future__ import annotations

import re

from idleonwikibot.core.logic.blocks import _TOKEN, Block, Leaf, Statement, _split_top

#: Operators an augmented assignment can be written with, grouped by precedence.
#: The lowest-precedence group that appears at the top level is the one that
#: decides where the leading term ends.
_PRECEDENCE = (("+", "-"), ("*", "/"))

#: Operators that do not commute, so ``X = X op a op b`` is not ``X op= a op b``.
_ONE_ONLY = frozenset({"-", "/"})

#: A header whose whole condition could be wrapped in one bracket. `for` is not
#: here: its header is `for x in range(...)`, which no bracket wraps, and the
#: span note the loop may carry would be inside anything that did.
_CONDITION = re.compile(r"^(if|elif|while) (.+):$")


def _top_level(text: str, operators: tuple[str, ...]) -> list[tuple[int, int, str]]:
    """``(start, end, operator)`` for each of ``operators`` at bracket depth zero.

    Tokenised rather than scanned character by character, so a bracket or an
    operator inside a string literal is not counted -- the corpus has both.
    """
    found: list[tuple[int, int, str]] = []
    depth = 0
    for match in _TOKEN.finditer(text):
        token = match.group()
        if token in "([":
            depth += 1
        elif token in ")]":
            depth -= 1
        elif depth == 0 and token in operators:
            found.append((match.start(), match.end(), token))
    return found


def _wraps_whole(text: str) -> bool:
    """Whether the opening bracket's match is the final character.

    ``(a * b)`` qualifies; ``(a) + (b)`` does not, because the first bracket
    closes in the middle. Walked, not matched -- a regular expression cannot
    count nesting.
    """
    if not text.startswith("("):
        return False
    depth = 0
    for match in _TOKEN.finditer(text):
        token = match.group()
        if token in "([":
            depth += 1
        elif token in ")]":
            depth -= 1
            if depth == 0:
                return match.end() == len(text)
    return False


def _augmentable(target: str, value: str) -> tuple[str, str] | None:
    """``(operator, remainder)`` if ``target = value`` is an augmented assignment.

    Returns None the moment anything is unclear, which is the whole discipline
    here: an augmented assignment that is wrong reads exactly as convincingly as
    one that is right.
    """
    for operators in _PRECEDENCE:
        found = _top_level(value, operators)
        if not found:
            continue
        start, end, operator = found[0]
        if value[:start].strip() != target:
            return None
        if operator in _ONE_ONLY and len(found) > 1:
            return None
        return operator, value[end:].strip()
    return None


def _shorten(text: str) -> str:
    """One statement line, with its brackets and its augmentation settled."""
    parts = _split_top(text, " = ")
    if len(parts) != 2:
        return text
    target, value = parts[0].strip(), parts[1].strip()
    if _wraps_whole(value):
        value = value[1:-1].strip()
    augmented = _augmentable(target, value)
    if augmented is not None:
        operator, remainder = augmented
        return f"{target} {operator}= {remainder}"
    return f"{target} = {value}"


def _shorten_header(header: str) -> str:
    """A condition with a bracket round the whole of it loses the bracket.

    Decision 60's rule, applied to the one place it had never reached. The
    header was left alone because this pass only ever rewrote assignments, and
    the result was that `WeeklyBoss.TaskQTY` asked the same question 26 times
    and bracketed it for the first 17 -- `if (WeeklyBoss("BossTask", 0) == 0):`
    above `elif WeeklyBoss("BossTask", 0) == 18:`. Whether a branch came from a
    real `if` or from a ternary is not something a reader should be able to
    tell, and it is not something they should have to.

    The same guard as everywhere else here: the bracket has to wrap the whole
    condition. Nothing reasons about precedence, so `(a) and (b)` keeps both.
    """
    found = _CONDITION.match(header)
    if found is None:
        return header
    keyword, condition = found.group(1), found.group(2)
    if not _wraps_whole(condition):
        return header
    return f"{keyword} {condition[1:-1].strip()}:"


def _shorten_statements(statements: list[Statement]) -> list[Statement]:
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Block):
            out.append(
                Block(
                    _shorten_header(statement.header),
                    _shorten_statements(statement.body),
                )
            )
        else:
            out.append(Leaf(_shorten(statement.text)))
    return out


def _is_else_tail(statement: Statement) -> bool:
    """Whether a statement is an ``else:`` or ``elif`` continuing a chain."""
    return isinstance(statement, Block) and (
        statement.header == "else:" or statement.header.startswith("elif ")
    )


def _collapsed_else(block: Block) -> list[Statement] | None:
    """An ``else:`` whose body is one ``if``, rewritten as ``elif`` plus its tail.

    In JavaScript ``else { if (a) {…} else {…} }`` holds exactly one statement --
    the ``if``, whose ``else`` is part of it. Rendered by indentation that inner
    ``else:`` reads as a second statement, which is why the survey counted 22 of
    these and there are really 37: the other 15 carry a tail.
    """
    if block.header != "else:" or not block.body:
        return None
    head, *tail = block.body
    if not isinstance(head, Block) or not head.header.startswith("if "):
        return None
    if not all(_is_else_tail(rest) for rest in tail):
        return None
    return [Block(f"el{head.header}", head.body), *tail]


def _elif(statements: list[Statement]) -> list[Statement]:
    """Flatten every ``else:`` that holds nothing but an ``if``.

    Applied innermost first and then repeatedly, because collapsing one lifts its
    tail up a level where the same shape may now be showing: ``RevProwCalc``
    nests six deep and comes out as one flat if/elif chain.
    """
    statements = [
        Block(s.header, _elif(s.body)) if isinstance(s, Block) else s
        for s in statements
    ]
    changed = True
    while changed:
        changed = False
        out: list[Statement] = []
        for statement in statements:
            collapsed = (
                _collapsed_else(statement) if isinstance(statement, Block) else None
            )
            if collapsed is None:
                out.append(statement)
            else:
                out.extend(collapsed)
                changed = True
        statements = out
    return statements


def shorten(statements: list[Statement]) -> list[Statement]:
    """Run every shorthand pass over one rule's statement tree."""
    return _elif(_shorten_statements(statements))
