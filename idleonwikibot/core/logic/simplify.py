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
from collections.abc import Iterator

from idleonwikibot.core.logic.blocks import (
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
    negated,
)
from idleonwikibot.core.logic.guards import property_guards
from idleonwikibot.core.logic.shorthand import shorten
from idleonwikibot.core.logic.spans import Spans, resolve_spans

# -- pass 1: de-alias --------------------------------------------------------


def _dealias(
    statements: list[Statement],
    inherited: dict[str, str],
    unreachable: dict[str, str] | None = None,
) -> list[Statement]:
    """Substitute container aliases away, block by block.

    ``aliases`` is copied per block so an alias set inside a loop does not leak
    out of it, while an alias set outside is still visible within -- which is how
    the compiler's own scoping works.

    **A name whose value is read where the substitution cannot reach is left
    alone** (:func:`_out_of_reach`). Dropping such a line loses game logic
    rather than tidying it: `Ninja.ActionREQ` sets `r` in both arms of a
    ternary, and `save.Ninja[floor(t)][0]` is a bare container path, so the
    `else` arm's assignment was recorded as an alias and dropped -- while the
    use, being *after* the block, kept the bare `r`. The page showed an `else:`
    with nothing under it. **12 rules on 1.20b**, and the only defect found all
    session where the page silently omits what the game does.
    """
    settled = _settled(statements) if unreachable is None else unreachable

    aliases = dict(inherited) if inherited else dict(settled)
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Block):
            out.append(
                Block(
                    _apply_aliases(statement.header, aliases),
                    _dealias(statement.body, aliases, settled),
                )
            )
            continue
        assignment = _assignment(statement.text)
        if assignment is not None and _is_temp(assignment[0]):
            target, value = assignment
            resolved = _apply_aliases(value, aliases)
            if _is_container_path(resolved) and settled.get(target) == resolved:
                # `e = save.DNSM`: record it and drop the line. Every later use of
                # `e` becomes the path itself.
                aliases[target] = resolved
                continue
            # The alias name has been reassigned to a computed value, so it no
            # longer stands for a container; forget it and keep the line.
            aliases.pop(target, None)
        out.append(Leaf(_apply_aliases(statement.text, aliases)))
    return out


def _settled(statements: list[Statement]) -> dict[str, str]:
    """Names that are one and the same container path at every assignment.

    **The condition under which dropping an assignment cannot lose anything.**
    Substituting one path for a name is right at every use only if the name
    means that path at every use; a name assigned two different paths in two
    branches has a use that neither substitution fits, so it is not aliased and
    both lines stay.

    The alternative -- alias positionally and veto only where a *use* is out of
    the block's reach -- was measured and kept losing: 4 rules still came out
    with a branch emptied, because a read can hide on the left of an assignment
    (`s.NjaDN1 = r` reads `s`) or inside a block header. Being right here is
    worth 39 extra alias lines across 1,070 rules.
    """
    values: dict[str, set[str]] = {}
    for target, value in _assignments(statements):
        if _is_temp(target):
            values.setdefault(target, set()).add(value)
    return {
        name: next(iter(seen))
        for name, seen in values.items()
        if len(seen) == 1 and _is_container_path(next(iter(seen)))
    }


def _assignments(statements: list[Statement]) -> Iterator[tuple[str, str]]:
    """Every assignment in a rule, blocks included, as target and value."""
    for statement in statements:
        if isinstance(statement, Block):
            yield from _assignments(statement.body)
            continue
        found = _assignment(statement.text)
        if found is not None:
            yield found


def _drop_dead_stores(statements: list[Statement]) -> list[Statement]:
    """Remove an assignment overwritten at the same level before any read.

    `e = save.DNSM` followed by `e = Talent(3) + 1` writes a value nothing ever
    sees. Dropping it is safe whatever the two values are, which is why it is
    its own rule rather than a case of the aliasing above -- and it is what
    keeps the aliaser's new caution from costing tidiness.
    """
    out: list[Statement] = []
    for index, statement in enumerate(statements):
        if isinstance(statement, Block):
            out.append(Block(statement.header, _drop_dead_stores(statement.body)))
            continue
        found = _assignment(statement.text)
        if (
            found is not None
            and _is_temp(found[0])
            # The store is dead; the *call* on its right is not. A
            # `_customBlock_` writes to the game's cache, so dropping the line
            # would drop that write -- the same guard `_drop_repeats` uses.
            and _repeatable(statement.text)
            and _overwritten(statements[index + 1 :], found[0])
        ):
            continue
        out.append(statement)
    return out


def _overwritten(rest: list[Statement], name: str) -> bool:
    """Whether the very next thing done with ``name`` is to write it again."""
    for statement in rest:
        if isinstance(statement, Block):
            return False
        found = _assignment(statement.text)
        if found is not None and found[0] == name:
            # `_ = _ + 1` overwrites *and* reads, so the earlier value is what
            # it is built from and dropping it would drop that.
            return name not in _NAMES.findall(found[1])
        if name in _NAMES.findall(statement.text):
            return False
    return False


# -- pass 2: the loop idiom --------------------------------------------------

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
        rebuilt = _as_range_loop(statement.header, body, out) or _as_guarded_loop(
            statement.header, body, out
        )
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


#: What a loop counter is called once the compiler's letter has gone. Numbered
#: across the whole rule rather than per nesting level, so no two loops in one
#: rule share a name and a reader never has to ask which `index` is meant.
COUNTER = "index"


def _named_counters(statements: list[Statement], taken: set[str] | None = None) -> list[Statement]:
    """Give every `for <letter> in range(...)` loop a name a reader can read.

    `for _ in range(5)` then reads `_` inside the body, and `_` means "I am not
    used" to everyone who has ever written Python -- while `for s` and `for r`
    say nothing at all. **129 rules on 1.20b** are renamed.

    Renamed only where the name is not used outside the loop, because that is
    the extent of what this can rewrite: the body is the block, and a counter
    read after the loop would be left pointing at a name that no longer exists.
    34 rules keep a letter for that reason.
    """
    taken = set() if taken is None else taken
    out: list[Statement] = []
    for position, statement in enumerate(statements):
        if isinstance(statement, Leaf):
            out.append(statement)
            continue
        counter = _range_counter(statement.header)
        rest = statements[:position] + statements[position + 1 :]
        if counter is None or _mentions(rest, counter):
            out.append(Block(statement.header, _named_counters(statement.body, taken)))
            continue
        fresh = _fresh_counter(taken)
        taken.add(fresh)
        renamed = Block(
            _rename(statement.header, counter, fresh),
            _named_counters(
                [
                    Block(one.header, one.body) if isinstance(one, Block) else one
                    for one in _renamed(statement.body, counter, fresh)
                ],
                taken,
            ),
        )
        out.append(renamed)
    return out


def _fresh_counter(taken: set[str]) -> str:
    name = COUNTER
    suffix = 2
    while name in taken:
        name, suffix = f"{COUNTER}{suffix}", suffix + 1
    return name


def _range_counter(header: str) -> str | None:
    """The counter of a `for <letter> in range(...)` header, if it has one."""
    found = _RANGE_LOOP.match(header.strip())
    return found.group(1) if found is not None and _is_temp(found.group(1)) else None


def _renamed(statements: list[Statement], old: str, new: str) -> list[Statement]:
    return [
        Block(_rename(one.header, old, new), _renamed(one.body, old, new))
        if isinstance(one, Block)
        else Leaf(_rename(one.text, old, new))
        for one in statements
    ]


def _rename(text: str, old: str, new: str) -> str:
    return re.sub(rf"(?<![\w.]){re.escape(old)}(?![\w])", new, text)


def _mentions(statements: list[Statement], name: str) -> bool:
    """Whether a name appears anywhere in these statements or their blocks."""
    for statement in statements:
        if isinstance(statement, Block):
            if name in _NAMES.findall(statement.header) or _mentions(statement.body, name):
                return True
            continue
        if name in _NAMES.findall(statement.text):
            return True
    return False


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


#: `<counter> < <bound> and (<name> = <counter>++, ..., <guard>)` -- a counted
#: loop with a guard welded into its own condition. The compiler writes a
#: "walk until this stops being true" loop this way, and 8 rules carry one.
_GUARDED = re.compile(
    r"for \((\w+) (<|<=) (.+?) and \((\w+) = (\w+)\+\+, (.+)\)\):"
)


def _as_guarded_loop(
    header: str, body: list[Statement], preceding: list[Statement]
) -> tuple[list[Statement], Block] | None:
    """`for (i < N and (n = i++, keep_going)):` as a range loop that breaks.

    The maintainer, on being shown one: *"n is literally just the i loop right?
    It reads really weird."* It is. `n = i++` takes the old `i`, so `n` runs
    0, 1, 2 ... and `i` is only its successor -- two names counting one thing,
    with the loop's real question buried behind them:

        for (i < round(SushiStuff("MaxTier", 0, 0) + 1)
             and (n = i++, save.Sushi[5][n] >= 0)):
            cache.DNSM.UNQ_sushi = n + 1

    The range is what the counter does; the guard is a separate question asked
    each pass, so it becomes the `if ... break` it always was.

    **The comma list can hold statements between the increment and the guard**,
    and they run on the stopping pass too -- `Breeding.TotalBreedChance` sets
    `cache.DNSM.PetszzBrDN1` every pass including the one that stops it. They
    are kept, in order, above the break. Only the last element of the list is
    the guard; that is what the comma operator means.

    Declined when the body still reads the raw counter, because then the two
    names are not counting one thing after all.
    """
    found = _GUARDED.fullmatch(header.strip())
    if found is None:
        return None
    counter, operator, limit, loop_var, stepped, rest = found.groups()
    if stepped != counter or loop_var == counter:
        return None
    parts = [one.strip() for one in _split_top(rest, ", ")]
    if not parts:
        return None
    *each_pass, guard = parts
    if not guard:
        return None
    # The loop variable carries the index; a body still reading `i` is a
    # different loop and is left alone.
    if any(_uses_statement(one, counter) for one in body):
        return None
    if any(_uses(one, counter) for one in each_pass):
        return None
    bound = limit.strip() if operator == "<" else f"{limit.strip()} + 1"
    stop = Block(f"if {negated(guard)}:", [Leaf("break")])
    inner: list[Statement] = [Leaf(one) for one in each_pass if one]
    inner.append(stop)
    inner.extend(body)
    _adopt_preceding_init(preceding, counter)
    return [], Block(f"for {loop_var} in range({bound}):", inner)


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
    """Fold the loop's counter initialiser back into the loop.

    Once the loop is a `range`, the ``counter = 0`` half is dead. A plain
    ``i = 0`` is dropped; a chained ``i = save.X = 0`` keeps its container half and
    loses only the counter's. Anything whose first target is not the counter is
    left, because it is not certainly the loop's.

    The initialiser is not always the line immediately above. Hoisting a comma
    initialiser out of the header (see ``rewrite_statements._n_for_statement``)
    puts several statements between it and the loop -- the compiler writes
    ``for (t = e++, cache.DNSM.PetszzBrDNq = t, s = 0, t = len(...); s < t; )``,
    so ``s = 0`` lands third of four. So this looks back past statements that
    **neither read nor write the counter**: those cannot change what it holds,
    which is what makes dropping the initialiser still safe. The scan stops at
    the first statement that touches it, and at the first block, whose body this
    cannot see into.
    """
    for position in range(len(preceding) - 1, -1, -1):
        statement = preceding[position]
        if not isinstance(statement, Leaf):
            return
        parts = [p.strip() for p in _split_top(statement.text, " = ")]
        if len(parts) >= 2 and parts[0] == counter:
            value = parts[-1]
            kept = parts[1:-1]  # middle targets: neither the counter nor the value
            preceding[position : position + 1] = [
                Leaf(f"{target} = {value}") for target in kept
            ]
            return
        if _uses(statement.text, counter):
            return


def _uses_statement(statement: Statement, name: str) -> bool:
    if isinstance(statement, Leaf):
        return _uses(statement.text, name) > 0
    return _uses(statement.header, name) > 0 or any(
        _uses_statement(child, name) for child in statement.body
    )


# -- pass 3: split chained assignments ---------------------------------------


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


# -- pass 4: collapse an adjacent intermediate -------------------------------


def _collapse(statements: list[Statement]) -> list[Statement]:
    """`s = <expr>` then one use of `s` on the next line becomes one line.

    The 829 the survey found. Safe because the two lines are adjacent -- nothing
    changes ``s``'s value between its assignment and its single use, so folding
    the expression into that use evaluates it in the same place, once -- **and**
    because nothing after that use reads ``s`` again. Folding removes the line
    that set the name, so a later reader would be left with a name nothing
    defines, holding whatever the letter meant before.

    That second condition used to be assumed rather than checked, and it held
    only because the reader was usually out of reach: a `for` header flattened
    across three lines did not parse as an assignment, so the fold could not
    fire beside one. Task 27's hoist fixed the parse and the latent case
    arrived -- `Spelunk.ShopUpgBonus` folded ``_ = []`` into ``e = _`` while the
    next line still assigned ``_`` into a cache field, which would have stored
    the boolean from four lines earlier.

    A value read more than once on the next line, or one carrying a side effect
    (``i++``), is left alone as before.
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
        folded = (
            _fold_pair(current, nxt, statements[i + 2 :])
            if isinstance(current, Leaf)
            else None
        )
        if folded is not None:
            out.append(folded)
            i += 2
        else:
            out.append(current)
            i += 1
    return out


def _fold_pair(
    current: Leaf, nxt: Statement | None, rest: list[Statement]
) -> Statement | None:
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
    if isinstance(nxt, Block) and any(_uses_statement(s, name) for s in nxt.body):
        # One use in the header is not one use in the block. A body still
        # reading the name would be left with nothing defining it.
        return None
    if _read_again(rest, name):
        return None
    substituted = _substitute(target_text, name, _bracket_if_needed(value))
    if isinstance(nxt, Leaf):
        return Leaf(substituted)
    return Block(substituted, nxt.body)


def _read_again(rest: list[Statement], name: str) -> bool:
    """Whether anything after the fold reads ``name`` before overwriting it.

    A later *read* is what makes the fold unsafe: removing the assignment would
    leave that reader holding whatever the letter meant before. A later
    *overwrite* is not -- the compiler reuses two-letter names constantly, and
    ``o = len(A)`` … ``for r in range(o)`` … ``o = len(B)`` is one name doing two
    unrelated jobs, where the first job is finished by the time the second
    starts. Refusing on the overwrite as well would keep `o` in the header of
    every loop that names something read once and reassigned later.

    A block is refused whenever it mentions the name at all: an assignment
    inside an `if` runs only sometimes, so it does not end the first job.
    """
    for statement in rest:
        if isinstance(statement, Block):
            if _uses_statement(statement, name):
                return True
            continue
        assignment = _assignment(statement.text)
        if assignment is not None and assignment[0] == name:
            # Overwritten without being read on the way: everything after this
            # is about a different value.
            return _uses(assignment[1], name) > 0
        if _uses(statement.text, name) > 0:
            return True
    return False


def _bracket_if_needed(value: str) -> str:
    """Parenthesise a folded expression when its top level has an operator.

    ``s = a + b`` folded into ``x * s`` must become ``x * (a + b)``, not
    ``x * a + b``. A bare path or a single call needs nothing.
    """
    return f"({value})" if _has_top_operator(value) else value


# -- pass 5: drop dead self-assignments --------------------------------------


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


#: Calls a repeated assignment may hold and still be dead. Everything here
#: returns a value and touches nothing; the game's own `_customBlock_` functions
#: write to its cache, so a repeat of one of those is not a repeat of nothing.
PURE_CALLS = frozenset({"str", "floor", "round", "ceil", "min", "max", "len", "abs"})

#: What a dead repeat is allowed to read. The four prefixes decisions 23 and 65
#: put on a read, so the test agrees with what the page says.
_PURE_READ = re.compile(r"^[\s\w.\[\]\"',+\-*/()]*$")


def _drop_repeats(statements: list[Statement]) -> list[Statement]:
    """Remove an assignment identical to the statement just before it.

    The compiler writes a comma expression that sets the same scratch name twice
    in a row -- `_ = str(save.UserInfo[0])` and then `_ = str(save.UserInfo[0])`
    -- and once the Haxe cast around the use is gone (Task 33) the second is left
    standing where the inliner used to swallow it. Measured on 1.20b: **23 such
    lines across the corpus, every one of them `name = str(<a save path>)`.**

    Only where the value can be read twice for the same answer. `str(save.X)` can;
    a `_customBlock_` call writes to the game's cache, and dropping a second one
    of those would be dropping a write.
    """
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Block):
            out.append(Block(statement.header, _drop_repeats(statement.body)))
            continue
        previous = out[-1] if out and not isinstance(out[-1], Block) else None
        if (
            previous is not None
            and previous.text.strip() == statement.text.strip()
            and _repeatable(statement.text)
        ):
            continue
        out.append(statement)
    return out


#: A  header, for renaming the counter.
_RANGE_LOOP = re.compile(r"^for (\w+) in range\b")


#: A bare identifier, for finding where a short name is read.
_NAMES = re.compile(r"(?<![\w.])([A-Za-z_]\w*)")


#: Anything shaped like a call, so a repeat is judged by what it calls.
_CALLED = re.compile(r"([A-Za-z_]\w*)\s*\(")


def _repeatable(text: str) -> bool:
    """Whether running this line twice gives what running it once gives."""
    assignment = _assignment(text)
    if assignment is None:
        return False
    value = assignment[1]
    calls = _CALLED.findall(value)
    return all(one in PURE_CALLS for one in calls) and bool(_PURE_READ.match(value))


# -- entry point -------------------------------------------------------------


def simplify(text: str) -> str:
    """Run every peephole pass over one rewritten rule and return the result.

    A rule with nothing to collapse comes back unchanged, character for character;
    that is what keeps the pass off the 726 rules that were already clean.
    """
    return simplify_counted(text)[0]



#: How long a repeated read has to be before naming it beats spelling it, and
#: how many times it has to appear. Both measured rather than chosen: below 40
#: characters the read is shorter than most names for it, and a read spelled
#: twice is not yet a pattern a reader has to hold.
_LONG_READ = 40
_REPEATS = 3

#: The head of a container read -- one of the game's four roots, a dotted path,
#: then a subscript. Anything else is a call or a bare name and is not a read
#: this can name.
_READ_HEAD = re.compile(r"\b(?:save|cache|CustomLists|CustomMaps)(?:\.\w+)+\[")

#: The last named segment of a container path, which is what the hoisted line
#: is named after.
_LAST_SEGMENT = re.compile(r"(\w+)\[")


def _name_repeats(statements: list[Statement]) -> list[Statement]:
    """Name a long read the rule spells out over and over.

    `WeeklyBoss.TaskQTY` asks 26 questions and answers 17 of them with
    `save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[N]`
    -- 87 characters of identical prefix on every branch, where the only thing
    that differs, and the only thing a reader is there to find, is `N`. Named
    once at the top, each branch is `return PlayerDATABASE_entry.Lv0[1]`.

    Named after what it is made of and nothing else. The path really is an
    entry of `PlayerDATABASE`, and that is all this knows -- calling it
    `chosen` or `this_player` would be a guess about meaning of exactly the
    kind decision 22 refuses.

    **Only a read that cannot change between its uses.** Two of the rules that
    look like candidates are inside loops --
    `save.Sailing[3][floor(cache.DNSM.SailzDN + index)]` is a different slot
    every time round -- so a name lifted above the loop would be one value
    standing for many. A path is only lifted when nothing in the rule assigns
    any name it mentions and nothing writes to its container.
    """
    reads = _repeated_reads(statements)
    if not reads:
        return statements
    written = _written_prefixes(statements)
    taken: set[str] = set()
    hoisted: list[Statement] = []
    out = statements
    for path in reads:
        if _overwritten_path(path, written) or _varies(path, statements):
            continue
        # Re-counted against what is left, not against the original. Naming the
        # 87-character path in `WeeklyBoss.TaskQTY` takes the 61-character path
        # inside it out of the body at the same time, and hoisting that one too
        # would put a line at the top that nothing below reads.
        if _times(out, path) < _REPEATS:
            continue
        name = _entry_name(path, taken)
        taken.add(name)
        hoisted.append(Leaf(f"{name} = {path}"))
        out = _replace_read(out, path, name)
    return hoisted + out


def _repeated_reads(statements: list[Statement]) -> list[str]:
    """The long reads spelled often enough to name, longest first.

    Longest first so that naming the outer read removes the inner one with it:
    `WeeklyBoss.TaskQTY` repeats both the 87-character path and the
    61-character path inside it, and they are the same repetition counted
    twice.
    """
    text = "\n".join(_render(statements))
    counted: dict[str, int] = {}
    for one in _container_reads(text):
        if len(one) >= _LONG_READ:
            counted[one] = counted.get(one, 0) + 1
    found = [one for one, count in counted.items() if count >= _REPEATS]
    return sorted(found, key=len, reverse=True)


def _times(statements: list[Statement], path: str) -> int:
    """How often this exact read is still spelled out in these statements."""
    return "\n".join(_render(statements)).count(path)


def _container_reads(text: str) -> list[str]:
    """Every `root.path[...]` read, with its subscripts balanced."""
    found: list[str] = []
    for match in _READ_HEAD.finditer(text):
        end = _read_end(text, match.end() - 1)
        if end > match.start():
            found.append(text[match.start() : end])
    return found


def _read_end(text: str, opened: int) -> int:
    """Where the subscript chain opening at ``opened`` finishes."""
    position, depth = opened, 0
    while position < len(text):
        if text[position] in "([":
            depth += 1
        elif text[position] in ")]":
            depth -= 1
            if depth == 0:
                position += 1
                if position < len(text) and text[position] == "[":
                    continue
                return position
        position += 1
    return -1


def _prefix(path: str) -> str:
    """The container a read starts from -- `save.PlayerDATABASE`."""
    return path.split("[", 1)[0]


def _written_prefixes(statements: list[Statement]) -> set[str]:
    """Every container this rule assigns into, at any depth."""
    written: set[str] = set()
    for statement in statements:
        if isinstance(statement, Block):
            written |= _written_prefixes(statement.body)
            continue
        parts = _split_top(statement.text, " = ")
        if len(parts) < 2:
            continue
        written.add(_prefix(parts[0].strip()))
    return written


def _overwritten_path(path: str, written: set[str]) -> bool:
    """Whether the rule writes anywhere inside, or above, this read.

    Compared as paths rather than as roots. A rule writing `save.DummyList`
    says nothing about `save.PlayerDATABASE`, and treating every `save.` write
    as touching every `save.` read refused 14 of the 15 reads worth naming.
    A write at or above the read's own container is what matters: `save.Thing`
    and `save.Thing[0].x` both make the read before the write and the read
    after it two different values.
    """
    container = _prefix(path)
    return any(
        container.startswith(target) or target.startswith(container)
        for target in written
    )


def _varies(path: str, statements: list[Statement]) -> bool:
    """Whether any name the read mentions is assigned anywhere in the rule.

    A loop counter is an assignment like any other, which is what keeps
    `save.Sailing[3][floor(cache.DNSM.SailzDN + index)]` where it is.
    """
    mentioned = set(_NAMES.findall(path))
    return bool(mentioned & _assigned_names(statements))


def _assigned_names(statements: list[Statement]) -> set[str]:
    """Every bare name this rule writes, counters included."""
    names: set[str] = set()
    for statement in statements:
        if isinstance(statement, Block):
            counter = _range_counter(statement.header)
            if counter is not None:
                names.add(counter)
            found = _RANGE_LOOP.match(statement.header.strip())
            if found is not None:
                names.add(found.group(1))
            names |= _assigned_names(statement.body)
            continue
        parts = _split_top(statement.text, " = ")
        if len(parts) < 2:
            continue
        # Bare names only -- a local, a counter, a temporary. A write to
        # `save.Thing` is a container write and `_overwritten_path` is the
        # guard for those; counting its root here would make every read of
        # anything under `save.` look as though it changed.
        target = parts[0].strip()
        if target.isidentifier():
            names.add(target)
    return names


def _entry_name(path: str, taken: set[str]) -> str:
    """What the hoisted line is called: the container it reads an entry of."""
    segments = _LAST_SEGMENT.findall(path)
    # The *first* segment, which is the container the read starts from.
    # `save.PlayerDATABASE[str(save.GetPlayersUsernames[...])]` is an entry of
    # `PlayerDATABASE`; the last segment is `OptionsListAccount`, which is a
    # container the subscript happens to consult on the way.
    base = f"{segments[0]}_entry" if segments else "entry"
    name, suffix = base, 2
    while name in taken:
        name, suffix = f"{base}{suffix}", suffix + 1
    return name


def _replace_read(statements: list[Statement], path: str, name: str) -> list[Statement]:
    return [
        Block(one.header.replace(path, name), _replace_read(one.body, path, name))
        if isinstance(one, Block)
        else Leaf(one.text.replace(path, name))
        for one in statements
    ]


#: What the compiler's scratch register is called once `_` has gone. `_` means
#: "I am not used" to everyone who has ever written Python, and this one is
#: used -- read on the next line, and often several lines further down. It is
#: not named after what it holds, because it holds a different thing each time
#: the compiler reaches for it; `temp` is what it is.
SCRATCH = "temp"

#: The compiler's scratch register as it arrives: a bare underscore, never part
#: of a longer name and never a member.
_SCRATCH_USE = re.compile(r"(?<![\w.])_(?![\w])")


def _named_scratch(statements: list[Statement]) -> list[Statement]:
    """Rename the bare `_` the compiler uses as a scratch register.

    The maintainer: *"Should never use _ as a variable name ... _ is also
    ambiguous to a human reader."* It is worse than ambiguous. Every other
    one-letter name the compiler picks says nothing; `_` says something, and
    the thing it says is false -- 267 lines across 43 rules read `_` after
    assigning it.

    Renamed to `temp`, and not to anything derived from what it holds, because
    it holds a different thing each time the compiler reaches for it:
    `Spelunk.ShopUpgBonus` gives it a cache probe, then `true`, then an empty
    list, then a running total. One register, reused, and `temp` says exactly
    that. Numbered only if the rule already has a `temp` of its own.
    """
    if not any(_SCRATCH_USE.search(one) for one in _render(statements)):
        return statements
    taken = {
        name
        for line in _render(statements)
        for name in _NAMES.findall(line)
    }
    name, suffix = SCRATCH, 2
    while name in taken:
        name, suffix = f"{SCRATCH}{suffix}", suffix + 1
    return _rescratched(statements, name)


def _rescratched(statements: list[Statement], name: str) -> list[Statement]:
    return [
        Block(
            _SCRATCH_USE.sub(name, one.header), _rescratched(one.body, name)
        )
        if isinstance(one, Block)
        else Leaf(_SCRATCH_USE.sub(name, one.text))
        for one in statements
    ]

#: A loop the range idiom could not count, as the rewriter spells it. The
#: compiler's own header survives every pass that might have turned it into a
#: `range`, and what is left over runs while a condition holds.
_UNCOUNTED_LOOP = re.compile(r"^for \((.*)\):$")


def _while_loops(statements: list[Statement]) -> list[Statement]:
    """`for (cond):` as `while cond:`, once nothing can count it any more.

    Runs after every pass that reads a `for (` header, because those passes are
    what turn the countable ones into `for x in range(n):`. What reaches here is
    a loop with a condition and no counter -- the compiler writes
    `for(setup; cond; )` and the initialiser was hoisted above the loop long
    before this -- so `while cond:` is what it does.

    The page claims to be Python-shaped and `for (cond):` is not: it names no
    variable, walks no sequence, and leaves a reader to work out that the
    bound is the condition. It also could not be read back. 31 rules on 1.20b
    carry one, and the page-against-bundle check could run none of them.
    """
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Leaf):
            out.append(statement)
            continue
        body = _while_loops(statement.body)
        out.append(Block(_while_header(statement.header), body))
    return out


def _while_header(header: str) -> str:
    """One loop header, as a `while` when that is all it is.

    A header still carrying a `;` holds a clause the initialiser hoist could
    not lift, and a `while` cannot say what it does. Nothing in this corpus
    reaches here with one -- the hoist takes every initialiser -- and a header
    that did would be left in the compiler's own spelling, where it is visible,
    rather than reworded into a claim about a loop this cannot make.
    """
    found = _UNCOUNTED_LOOP.fullmatch(header)
    if found is None or len(_split_top(found.group(1), ";")) != 1:
        return header
    return f"while {found.group(1)}:"


def simplify_counted(text: str) -> tuple[str, Spans]:
    """:func:`simplify`, plus what the span pass wrote and what it refused.

    The counts are the honest ceiling of the span work and are reported per run,
    so a caller that wants them does not have to re-derive them from the text.
    """
    lines = text.split("\n")
    statements, _ = _parse(lines, 0, 0)
    statements = _drop_dead_stores(statements)
    statements = _dealias(statements, {})
    statements = property_guards(statements)
    # Again, because the guard pass resolves a temporary into the container
    # it holds and the binding above it is then read by nothing. The first
    # sweep could not know that: it ran while the guard still named `e`.
    statements = _drop_dead_stores(statements)
    statements = _loop_idiom(statements)
    statements = _split_chains(statements)
    statements = _collapse(statements)
    statements = _drop_self_assign(statements)
    statements = _drop_repeats(statements)
    # After every pass that moves a statement, for the same reason the spans
    # below are. Renaming earlier changed what the collapse was willing to fold:
    # in `Breeding.ShinyBonusS` the inner loop's bound `o = len(...)` no longer
    # folded into its own header once both it and the outer counter were called
    # `index`, so the fold was refused and the rule came out with two different
    # values under one name. The shape is settled first; the naming is the last
    # thing that happens to it.
    statements = _named_counters(statements)
    statements = _named_scratch(statements)
    # After the counters, so a hoisted read cannot be given a name the
    # counter pass is about to hand to a loop.
    statements = _name_repeats(statements)
    # After the collapse, because that is what puts the loop's real bound into
    # the `range(...)` header -- before it the bound is often still a temporary,
    # and `range(o)` says nothing a reader can use.
    statements, spans = resolve_spans(statements)
    # After every pass that reads a `for (` header, and after the span pass,
    # which asks the same question of the same spelling.
    statements = _while_loops(statements)
    # Last, because a shorthand is only safe once the statement is final: the
    # collapse above brackets what it folds in, and those brackets are exactly
    # what the bracket pass then has grounds to remove.
    return "\n".join(_render(shorten(statements))), spans
