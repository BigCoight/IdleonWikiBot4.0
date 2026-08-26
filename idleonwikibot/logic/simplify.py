"""Collapse the minifier's scaffolding out of the rewritten logic.

The rewriter prints a faithful statement-by-statement account of the game's
compiled logic, but the compiler's scaffolding survives it. A container is parked
in a one-or-two-letter alias (``e = save.DNSM`` … ``e.AtomBonCalc1 = s``); a value
is parked in a temporary and read on the very next line; a counted loop is spelled
``for (i = 0; i < 9)`` with ``s = i++`` as its first act. None of that is game
logic -- all of it is the shape minified JavaScript takes -- and it is what the maintainer
meant by "a bunch of intermediate maths to get a final value".

This module is a *positional peephole*, per decision 46. It reads the rewriter's
rendered text -- its own output, which the standards let it work on with ordinary
string tools rather than the parse tree -- parses it back into a tree of
statements by indentation, and rewrites each block by looking at a statement and
the ones beside it. It never consults the parse tree: the tree's questions were
all answered by the rewriter, and the questions here -- does the next line use
this temporary, what does this alias currently point at -- are about the statement
*stream*, which a peephole sees and the tree does not.

The passes run in a fixed order, each narrowing what the next has to cope with:

    de-alias -> loop idiom -> chained split -> adjacent collapse

De-aliasing first turns ``e.Field`` back into ``save.DNSM.Field`` so every later
pass sees the real target. The loop idiom claims ``s = i++`` before adjacent
collapse could mistake it for an ordinary temporary. Chained assignments are split
before the collapse tidies what is left.

Nothing here widens a transform to make one awkward rule fit: a shape a pass does
not recognise is left exactly as it was, to be counted as residue (see
:mod:`logic.residue`), not bent into a plausible-looking shape.

The tree these passes walk, and the text primitives they use to pick a statement
apart, live in :mod:`logic.blocks`. The statement *shorthands* -- augmented
assignment, redundant brackets, `elif` -- live in :mod:`logic.shorthand`: they
rewrite a statement into a shorter form of itself, where everything here is
removing scaffolding the compiler put in.
"""


from __future__ import annotations

import re

from idleonwikibot.logic.blocks import (
    Block,
    Leaf,
    Statement,
    _apply_aliases,
    _assignment,
    _has_top_operator,
    _is_container_path,
    _is_temp,
    _parse,
    _render,
    _split_top,
    _substitute,
    _uses,
)
from idleonwikibot.logic.shorthand import shorten

#: How the compiler spells "does this object have this key". It is a literal
#: string in text this project generated itself, so locating one is exact rather
#: than a pattern match that might be wrong.
_OWN_PROPERTY = "Object.prototype.hasOwnProperty.call("

#: The prefix marking the developer's cache, from `logic.rewrite_base`. Repeated
#: rather than imported: this pass reads rendered text and knows nothing else
#: about the rewriter.
_CACHE = "cache."

# -- pass 1: de-alias --------------------------------------------------------


def _dealias(statements: list[Statement], inherited: dict[str, str]) -> list[Statement]:
    """Substitute container aliases away, block by block.

    ``aliases`` is copied per block so an alias set inside a loop does not leak
    out of it, while an alias set outside is still visible within -- which is how
    the compiler's own scoping works.
    """
    aliases = dict(inherited)
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Block):
            out.append(Block(_apply_aliases(statement.header, aliases), _dealias(statement.body, aliases)))
            continue
        assignment = _assignment(statement.text)
        if assignment is not None and _is_temp(assignment[0]):
            target, value = assignment
            resolved = _apply_aliases(value, aliases)
            if _is_container_path(resolved):
                # `e = save.DNSM`: record it and drop the line. Every later use of
                # `e` becomes the path itself.
                aliases[target] = resolved
                continue
            # The alias name has been reassigned to a computed value, so it no
            # longer stands for a container; forget it and keep the line.
            aliases.pop(target, None)
        out.append(Leaf(_apply_aliases(statement.text, aliases)))
    return out

# -- pass 2: read a property guard as the question it asks --------------------


def _property_guards(statements: list[Statement]) -> list[Statement]:
    """`hasOwnProperty(X, "K")` as a membership test, or as a cache probe.

    On an ordinary container the call asks whether a key is present, and `"K" in
    X` says that. On the developer's cache it asks something else entirely -- *has
    this been worked out yet* -- and 55 of the corpus's 65 guarded rules are on
    the cache (decision 65). Rendering those as a membership test is technically
    correct and tells the reader the wrong thing, which is the failure this
    project cares about most.

    This runs **after** de-aliasing, and that is why it is here rather than at the
    parse tree with the other notation transforms. The compiler parks the
    container in a temporary -- `e = cache.DNSM` … `hasOwnProperty(e, "K")` --
    so at the tree the container is `e` and the question cannot be answered.
    By this point it is `cache.DNSM` and it can.
    """
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Block):
            out.append(
                Block(_read_guards(statement.header), _property_guards(statement.body))
            )
        else:
            out.append(Leaf(_read_guards(statement.text)))
    return out


def _read_guards(line: str) -> str:
    """Every property guard in one line, rewritten. Others are left alone."""
    while True:
        start = line.find(_OWN_PROPERTY)
        if start < 0:
            return line
        end = _closing_bracket(line, start + len(_OWN_PROPERTY))
        if end < 0:
            return line
        arguments = _split_top(line[start + len(_OWN_PROPERTY) : end], ", ")
        if len(arguments) != 2:
            return line
        negated = line[:start].endswith("!")
        head = line[: start - 1] if negated else line[:start]
        container, key = arguments[0].strip(), arguments[1].strip()
        line = head + _guard(container, key, negated) + line[end + 1 :]


def _closing_bracket(text: str, position: int) -> int:
    """Where the bracket opened before ``position`` closes, or -1."""
    depth = 1
    for index in range(position, len(text)):
        if text[index] in "([":
            depth += 1
        elif text[index] in ")]":
            depth -= 1
            if depth == 0:
                return index
    return -1


def _guard(container: str, key: str, negated: bool) -> str:
    """One guard, as either a membership test or a cache probe."""
    if not container.startswith(_CACHE):
        return f"{key} {'not in' if negated else 'in'} {container}"
    path = _cache_path(container, key)
    return f"{path} {'is not set' if negated else 'is set'}"


def _cache_path(container: str, key: str) -> str:
    """Where a cache entry lives, written as the path the rule itself writes to.

    A literal key becomes an attribute -- `cache.DNSM.AtomBonCalc1` -- which is
    exactly how the lines under the guard refer to it, so guard and body name the
    same thing. A computed key keeps the subscript it needs.
    """
    if len(key) > 2 and key[0] == '"' == key[-1] and key[1:-1].isidentifier():
        return f"{container}.{key[1:-1]}"
    return f"{container}[{key}]"


# -- pass 3: the loop idiom --------------------------------------------------

_COUNTER_STEP = re.compile(r"^([A-Za-z_]{1,2}\d*) = ([A-Za-z_]{1,2}\d*)\+\+$")


def _loop_idiom(statements: list[Statement]) -> list[Statement]:
    """`for (i = 0; i < 9): / s = i++` becomes `for s in range(9):`.

    The counter, its bound and the loop variable all come out of the header and
    the ``s = i++`` first line. A `range` says what the loop does; the ``i++``
    bookkeeping says only how the compiler counted.
    """
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Leaf):
            out.append(statement)
            continue
        body = _loop_idiom(statement.body)
        rebuilt = _as_range_loop(statement.header, body, out)
        if rebuilt is None:
            out.append(Block(statement.header, body))
        else:
            hoisted, block = rebuilt
            # The initialiser runs once, before the loop -- not each iteration.
            # Putting it in the body would reset the accumulator every pass, which
            # is a change of meaning, not a tidy-up.
            out.extend(hoisted)
            out.append(block)
    return out


def _as_range_loop(
    header: str, body: list[Statement], preceding: list[Statement]
) -> tuple[list[Statement], Block] | None:
    """A `for` block as ``(statements to run before it, the range loop)``, or None.

    ``preceding`` is the statements already emitted in this scope; a counter
    initialised just before the loop (``i = save.X = 0``, or a plain ``i = 0``) is
    adopted -- its container half is kept, its counter half dropped.
    """
    inside = re.fullmatch(r"for \((.*)\):", header)
    if inside is None or not body or not isinstance(body[0], Leaf):
        return None
    step = _COUNTER_STEP.match(body[0].text)
    if step is None:
        return None
    loop_var, counter = step.group(1), step.group(2)

    clauses = [c.strip() for c in _split_top(inside.group(1), ";")]
    bound = _range_bound(clauses, counter)
    if bound is None:
        return None
    remainder = body[1:]
    # The counter must not be needed in the body -- the loop variable carries the
    # index. If the body still reads `i`, this is not a plain counted loop.
    if any(_uses_statement(statement, counter) for statement in remainder):
        return None

    hoisted = _counter_init(clauses, counter)
    _adopt_preceding_init(preceding, counter)
    return hoisted, Block(f"for {loop_var} in range({bound}):", remainder)


def _range_bound(clauses: list[str], counter: str) -> str | None:
    """The `range` bound from a `counter < N` (or `<= N`) clause."""
    for clause in clauses:
        match = re.fullmatch(rf"{re.escape(counter)} (<|<=) (.+)", clause)
        if match is not None:
            limit = match.group(2).strip()
            return limit if match.group(1) == "<" else f"{limit} + 1"
    return None


def _counter_init(clauses: list[str], counter: str) -> list[Statement]:
    """The non-counter half of an initialiser clause, hoisted before the loop.

    ``for (i = save.DNSM.AtomBonCalc1 = 0; …)`` initialises both the counter and a
    real container field. The field assignment is game logic and is kept; the
    ``i = 0`` half is the counter's and goes.
    """
    for clause in clauses:
        parts = _split_top(clause, " = ")
        if len(parts) >= 2 and parts[0].strip() == counter:
            targets = [p.strip() for p in parts[:-1]]
            value = parts[-1].strip()
            kept = [t for t in targets if t != counter]
            return [Leaf(f"{t} = {value}") for t in kept]
    return []


def _adopt_preceding_init(preceding: list[Statement], counter: str) -> None:
    """Fold a counter initialiser sitting right before the loop back into it.

    Once the loop is a `range`, the ``counter = 0`` half is dead. A plain
    ``i = 0`` is dropped; a chained ``i = save.X = 0`` keeps its container half and
    loses only the counter's. Anything whose first target is not the counter is
    left, because it is not certainly the loop's.
    """
    if not preceding or not isinstance(preceding[-1], Leaf):
        return
    parts = [p.strip() for p in _split_top(preceding[-1].text, " = ")]
    if len(parts) < 2 or parts[0] != counter:
        return
    value = parts[-1]
    kept = parts[1:-1]  # middle targets: neither the counter nor the value
    preceding.pop()
    preceding.extend(Leaf(f"{target} = {value}") for target in kept)


def _uses_statement(statement: Statement, name: str) -> bool:
    if isinstance(statement, Leaf):
        return _uses(statement.text, name) > 0
    return _uses(statement.header, name) > 0 or any(
        _uses_statement(child, name) for child in statement.body
    )


# -- pass 4: split chained assignments ---------------------------------------


def _split_chains(statements: list[Statement]) -> list[Statement]:
    """`a = save.X.Field = 0` becomes two plain assignments.

    Order preserved as the compiler wrote it -- the rightmost target is assigned
    first in JavaScript, but these values are constants or fresh reads, so the
    order is immaterial and source order reads more naturally.
    """
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Block):
            out.append(Block(statement.header, _split_chains(statement.body)))
            continue
        parts = _split_top(statement.text, " = ")
        if len(parts) >= 3:
            targets = [p.strip() for p in parts[:-1]]
            value = parts[-1].strip()
            out.extend(Leaf(f"{target} = {value}") for target in targets)
        else:
            out.append(statement)
    return out


# -- pass 5: collapse an adjacent intermediate -------------------------------


def _collapse(statements: list[Statement]) -> list[Statement]:
    """`s = <expr>` then one use of `s` on the next line becomes one line.

    The 829 the survey found. Safe because the two lines are adjacent: nothing
    changes ``s``'s value between its assignment and its single use, so folding
    the expression into that use evaluates it in the same place, once. A value
    read more than once, or one carrying a side effect (``i++``), is left alone.
    """
    statements = [
        Block(s.header, _collapse(s.body)) if isinstance(s, Block) else s
        for s in statements
    ]
    out: list[Statement] = []
    i = 0
    while i < len(statements):
        current = statements[i]
        nxt = statements[i + 1] if i + 1 < len(statements) else None
        folded = _fold_pair(current, nxt) if isinstance(current, Leaf) else None
        if folded is not None:
            out.append(folded)
            i += 2
        else:
            out.append(current)
            i += 1
    return out


def _fold_pair(current: Leaf, nxt: Statement | None) -> Statement | None:
    if nxt is None:
        return None
    assignment = _assignment(current.text)
    if assignment is None:
        return None
    name, value = assignment
    if not _is_temp(name) or "++" in value or "--" in value:
        return None
    target_text = nxt.text if isinstance(nxt, Leaf) else nxt.header
    if _uses(target_text, name) != 1:
        return None
    substituted = _substitute(target_text, name, _bracket_if_needed(value))
    if isinstance(nxt, Leaf):
        return Leaf(substituted)
    return Block(substituted, nxt.body)


def _bracket_if_needed(value: str) -> str:
    """Parenthesise a folded expression when its top level has an operator.

    ``s = a + b`` folded into ``x * s`` must become ``x * (a + b)``, not
    ``x * a + b``. A bare path or a single call needs nothing.
    """
    return f"({value})" if _has_top_operator(value) else value


# -- pass 6: drop dead self-assignments --------------------------------------


def _drop_self_assign(statements: list[Statement]) -> list[Statement]:
    """Remove ``X = X`` lines, which are a no-op left over from inlining.

    The rewriter's own inliner substitutes a single-use container alias -- ``e``
    for ``save.DNSM`` -- at every use, including the line that first set it, so
    ``e = save.DNSM`` becomes ``save.DNSM = save.DNSM``. A collapse can leave the
    same shape. Reading a save path and writing it straight back changes nothing,
    so the line is dead and goes.
    """
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Block):
            out.append(Block(statement.header, _drop_self_assign(statement.body)))
            continue
        assignment = _assignment(statement.text)
        if assignment is not None and assignment[0] == assignment[1]:
            continue
        out.append(statement)
    return out


# -- entry point -------------------------------------------------------------


def simplify(text: str) -> str:
    """Run every peephole pass over one rewritten rule and return the result.

    A rule with nothing to collapse comes back unchanged, character for character;
    that is what keeps the pass off the 726 rules that were already clean.
    """
    lines = text.split("\n")
    statements, _ = _parse(lines, 0, 0)
    statements = _dealias(statements, {})
    statements = _property_guards(statements)
    statements = _loop_idiom(statements)
    statements = _split_chains(statements)
    statements = _collapse(statements)
    statements = _drop_self_assign(statements)
    # Last, because a shorthand is only safe once the statement is final: the
    # collapse above brackets what it folds in, and those brackets are exactly
    # what the bracket pass then has grounds to remove.
    return "\n".join(_render(shorten(statements)))
