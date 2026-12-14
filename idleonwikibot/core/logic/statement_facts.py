"""What a peephole pass asks of one statement: what it assigns, whether it reads a name, whether running it twice changes anything."""

from __future__ import annotations

import re
from collections.abc import Iterator

from idleonwikibot.core.logic.blocks import (
    Block,
    Leaf,
    Statement,
    group_of,
    split_assignment,
    split_top,
    uses,
)


def chained(text: str) -> Iterator[tuple[str, str]]:
    """``a = b = c`` as a write to ``a`` and a write to ``b``, both of ``c``."""
    parts = [one.strip() for one in split_top(text, " = ")]
    if len(parts) < 2:
        return
    value = parts[-1]
    for target in parts[:-1]:
        yield target, value


def clause_assignments(header: str) -> Iterator[tuple[str, str]]:
    """Every assignment carried in a block header, one comma clause at a time."""
    text = header.strip()
    for keyword in ("for (", "while ", "elif ", "if ", "for "):
        text = text.removeprefix(keyword)
    for clause in split_top(text, ", "):
        yield from chained(clause.strip())


def assignments(statements: list[Statement]) -> Iterator[tuple[str, str]]:
    """Every assignment in a rule, blocks, headers and chains included.

    **A chain writes every name in it, and a header assigns.**
    `s = cache.DNSM.LabzzDist2 = 0` is the counter's initialiser and a cache
    write in one line, and `for (s = 0; 7 > s;)` puts the same thing in a place
    a walk over statement bodies never reaches. Either way a name whose only
    *seen* assignment is a container path looks settled when it is really the
    loop's counter, and the alias goes into the counter: `Labb.Dist` read
    `while save.PlayerDATABASE < 7` and `e = save.PlayerDATABASE++`.
    """
    for statement in statements:
        if isinstance(statement, Block):
            yield from clause_assignments(statement.header.rstrip(":"))
            yield from assignments(statement.body)
            continue
        yield from chained(statement.text)


def uses_statement(statement: Statement, name: str) -> bool:
    if isinstance(statement, Leaf):
        return uses(statement.text, name) > 0
    return uses(statement.header, name) > 0 or any(
        uses_statement(child, name) for child in statement.body
    )


def repeatable(text: str) -> bool:
    """Whether running this line twice gives what running it once gives."""
    assignment = split_assignment(text)
    if assignment is None:
        return False
    value = assignment[1]
    calls = [group_of(one, 1) for one in CALLED.finditer(value)]
    return all(one in PURE_CALLS for one in calls) and bool(PURE_READ.match(value))


#: Anything shaped like a call, so a repeat is judged by what it calls.
CALLED = re.compile(r"([A-Za-z_]\w*)\s*\(")


#: What a dead repeat is allowed to read. The four prefixes decisions 23 and 65
#: put on a read, so the test agrees with what the page says.
PURE_READ = re.compile(r"^[\s\w.\[\]\"',+\-*/()]*$")


#: Calls a repeated assignment may hold and still be dead. Everything here
#: returns a value and touches nothing; the game's own `_customBlock_` functions
#: write to its cache, so a repeat of one of those is not a repeat of nothing.
PURE_CALLS = frozenset({"str", "floor", "round", "ceil", "min", "max", "len", "abs"})
