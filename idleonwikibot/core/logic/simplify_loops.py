"""Pass 2 of the peephole: the minifier's counting loops, read back as ``for ... in range``."""

from __future__ import annotations

import re

from idleonwikibot.core.logic.blocks import (
    Block,
    Leaf,
    Statement,
    group_of,
    is_temp,
    names_in,
    negated,
    split_top,
    uses,
)
from idleonwikibot.core.logic.statement_facts import assignments, uses_statement

_COUNTER_STEP = re.compile(r"^([A-Za-z_]{1,2}\d*) = ([A-Za-z_]{1,2}\d*)\+\+$")


def loop_idiom(statements: list[Statement]) -> list[Statement]:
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
        body = loop_idiom(statement.body)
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


def named_counters(statements: list[Statement], taken: set[str] | None = None) -> list[Statement]:
    """Give every `for <letter> in range(...)` loop a name a reader can read.

    `for _ in range(5)` then reads `_` inside the body, and `_` means "I am not
    used" to everyone who has ever written Python -- while `for s` and `for r`
    say nothing at all. **182 of the corpus's 227 range loops** are renamed.

    Renamed only where the name is not used outside the loop, because that is
    the extent of what this can rewrite: the body is the block, and a counter
    read after the loop would be left pointing at a name that no longer exists.
    34 rules keep a letter for that reason.

    **And only where the body does not write it.** The compiler reuses a letter
    within one loop -- `Labb.Dist` takes the counter into `e` and then puts the
    cache in `e` four lines later -- and `index` is a promise about what the
    name holds that the second line breaks. The letter stays there, which says
    the true thing: one name, two uses, exactly as the game wrote it.
    """
    taken = set() if taken is None else taken
    out: list[Statement] = []
    for position, statement in enumerate(statements):
        if isinstance(statement, Leaf):
            out.append(statement)
            continue
        counter = range_counter(statement.header)
        rest = statements[:position] + statements[position + 1 :]
        if (
            counter is None
            or _mentions(rest, counter)
            or _written_in(statement.body, counter)
        ):
            out.append(Block(statement.header, named_counters(statement.body, taken)))
            continue
        fresh = _fresh_counter(taken)
        taken.add(fresh)
        renamed = Block(
            _rename(statement.header, counter, fresh),
            named_counters(
                [
                    Block(one.header, one.body) if isinstance(one, Block) else one
                    for one in _renamed(statement.body, counter, fresh)
                ],
                taken,
            ),
        )
        out.append(renamed)
    return out


def _written_in(statements: list[Statement], name: str) -> bool:
    """Whether these statements assign to this bare name."""
    return any(
        target == name for target, _value in assignments(statements)
    )


def _fresh_counter(taken: set[str]) -> str:
    name = COUNTER
    suffix = 2
    while name in taken:
        name, suffix = f"{COUNTER}{suffix}", suffix + 1
    return name


def range_counter(header: str) -> str | None:
    """The counter of a `for <letter> in range(...)` header, if it has one."""
    found = RANGE_LOOP.match(header.strip())
    return found.group(1) if found is not None and is_temp(found.group(1)) else None


def _renamed(statements: list[Statement], old: str, new: str) -> list[Statement]:
    """Rename one counter through a body, stopping where the name is redeclared.

    **A nested loop over the same letter is a different variable.** The
    compiler reuses one letter for both loops of a nested pair, and renaming
    straight through made the inner header read `for index in range(3)` inside
    a loop already called `index` -- two counters, one name. Worse, the inner
    then looked as though it had been named already, so nothing renamed it and
    the collision stood: `PostOfficeINFO.SpecificBonus` had it.
    """
    out: list[Statement] = []
    for one in statements:
        if isinstance(one, Block):
            if range_counter(one.header) == old:
                out.append(one)
                continue
            out.append(Block(_rename(one.header, old, new), _renamed(one.body, old, new)))
            continue
        out.append(Leaf(_rename(one.text, old, new)))
    return out


def _rename(text: str, old: str, new: str) -> str:
    return re.sub(rf"(?<![\w.]){re.escape(old)}(?![\w])", new, text)


def _mentions(statements: list[Statement], name: str) -> bool:
    """Whether a name appears anywhere in these statements or their blocks."""
    for statement in statements:
        if isinstance(statement, Block):
            if name in names_in(statement.header) or _mentions(statement.body, name):
                return True
            continue
        if name in names_in(statement.text):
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

    clauses = [c.strip() for c in split_top(inside.group(1), ";")]
    bound = _range_bound(clauses, counter)
    if bound is None:
        return None
    remainder = body[1:]
    # The counter must not be needed in the body -- the loop variable carries the
    # index. If the body still reads `i`, this is not a plain counted loop.
    if any(uses_statement(statement, counter) for statement in remainder):
        return None

    hoisted = _counter_init(clauses, counter)
    _adopt_preceding_init(preceding, counter)
    return hoisted, Block(f"for {loop_var} in range({bound}):", remainder)


#: `<counter> < <bound> and (<name> = <counter>++, ..., <guard>)` -- a counted
#: loop with a guard welded into its own condition. The compiler writes a
#: "walk until this stops being true" loop this way, and 8 rules carry one.
_GUARDED = re.compile(
    r"for \((?P<counter>\w+) (?P<operator><|<=) (?P<limit>.+?) and "
    r"\((?P<loop_var>\w+) = (?P<stepped>\w+)\+\+, (?P<rest>.+)\)\):"
)


def _as_guarded_loop(
    header: str, body: list[Statement], preceding: list[Statement]
) -> tuple[list[Statement], Block] | None:
    """`for (i < N and (n = i++, keep_going)):` as a range loop that breaks.

    `n` is the `i` loop under a second name. `n = i++` takes the old `i`, so
    `n` runs 0, 1, 2 ... and `i` is only its successor -- two names counting one
    thing, with the loop's real question buried behind them:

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
    counter, operator, limit, loop_var, stepped, rest = (
        group_of(found, name) for name in ("counter", "operator", "limit", "loop_var", "stepped", "rest")
    )
    if stepped != counter or loop_var == counter:
        return None
    parts = [one.strip() for one in split_top(rest, ", ")]
    if not parts:
        return None
    *each_pass, guard = parts
    if not guard:
        return None
    # The loop variable carries the index; a body still reading `i` is a
    # different loop and is left alone.
    if any(uses_statement(one, counter) for one in body):
        return None
    if any(uses(one, counter) for one in each_pass):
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
            limit = group_of(match, 2).strip()
            return limit if group_of(match, 1) == "<" else f"{limit} + 1"
    return None


def _counter_init(clauses: list[str], counter: str) -> list[Statement]:
    """The non-counter half of an initialiser clause, hoisted before the loop.

    ``for (i = save.DNSM.AtomBonCalc1 = 0; …)`` initialises both the counter and a
    real container field. The field assignment is game logic and is kept; the
    ``i = 0`` half is the counter's and goes.
    """
    for clause in clauses:
        parts = split_top(clause, " = ")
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
        parts = [p.strip() for p in split_top(statement.text, " = ")]
        if len(parts) >= 2 and parts[0] == counter:
            value = parts[-1]
            kept = parts[1:-1]  # middle targets: neither the counter nor the value
            preceding[position : position + 1] = [
                Leaf(f"{target} = {value}") for target in kept
            ]
            return
        if uses(statement.text, counter):
            return




#: A `for x in range(...)` header, for renaming the counter.
RANGE_LOOP = re.compile(r"^for (\w+) in range\b")
