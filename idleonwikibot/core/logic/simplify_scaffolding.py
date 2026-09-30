"""The peephole passes that remove what the minifier put in.

Five passes, each narrowing what the next has to cope with, and each one
removing scaffolding rather than shortening a statement a person would have
written:

    de-alias -> loop idiom -> chained split -> adjacent collapse -> dead stores

De-aliasing runs first so every later pass sees the real target rather than a
one-letter alias of it. The loop idiom claims ``s = i++`` before the adjacent
collapse could mistake it for an ordinary temporary. Chained assignments are
split before the collapse tidies what is left.

**A shape a pass does not recognise is left exactly as it was.** Nothing here
widens a transform to make one awkward rule fit: the residue is counted (see
:mod:`logic.residue`) rather than bent into a plausible-looking shape, because a
rule the peephole half-understood and rewrote anyway is indistinguishable from
one it read correctly.

These are the passes; :mod:`logic.simplify` is the order they run in, and
:mod:`logic.simplify_hoists` is the separate business of giving a repeated read
a name.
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
    _split_top,
    _substitute,
    _uses,
    negated,
)

# -- pass 1: de-alias --------------------------------------------------------


def _dealias(statements: list[Statement]) -> list[Statement]:
    """Substitute container aliases away, in the order the rule runs.

    **An alias reaches a use only once it has been assigned.** The map starts
    empty and fills as the walk goes, and it is threaded through a block rather
    than copied into one: `var` is function-scoped, so `e = save.DNSM` set
    inside an `if` is still the cache after it, and an alias set inside a loop
    holds the same path on the pass after. Seeding it with every name the rule
    ever aliases instead put the path at uses *above* the assignment, where the
    name still held whatever it held before -- `Divinity.Bonus_Minor` read
    `if cache.DNSM == -1` where the game tests its own input, and
    `Labb.ChipRepoCHIP` read `"QTYowned" == CustomLists.ChipDesc[floor(i)]`.

    **A name whose value is read where the substitution cannot reach is left
    alone** (:func:`_settled`). Dropping such a line loses game logic
    rather than tidying it: `Ninja.ActionREQ` sets `r` in both arms of a
    ternary, and `save.Ninja[floor(t)][0]` is a bare container path, so the
    `else` arm's assignment was recorded as an alias and dropped -- while the
    use, being *after* the block, kept the bare `r`. The page showed an `else:`
    with nothing under it. **12 rules on 1.20b**, and the only defect found all
    session where the page silently omits what the game does.
    """
    return _dealiased(statements, {}, _settled(statements))


def _dealiased(
    statements: list[Statement],
    aliases: dict[str, str],
    settled: dict[str, str],
) -> list[Statement]:
    """One block's statements, with ``aliases`` carried through and updated."""
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Block):
            header = _apply_aliases(statement.header, aliases)
            # An alias set inside a block is still set after it -- `var` is
            # function-scoped -- **unless the block leaves the rule.**
            # `Divinity.Bonus_Minor` puts `t = DNSM` inside an `if` that ends
            # in a `return`, so the lines below it run only when that branch
            # did not, and `t` there is still the rule's own input.
            inner = dict(aliases)
            out.append(Block(header, _dealiased(statement.body, inner, settled)))
            if not _returns(statement.body):
                aliases.clear()
                aliases.update(inner)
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
            yield from _clause_assignments(statement.header.rstrip(":"))
            yield from _assignments(statement.body)
            continue
        yield from _chained(statement.text)


def _returns(statements: list[Statement]) -> bool:
    """Whether anything in this block can leave the rule."""
    for one in statements:
        if isinstance(one, Block):
            if _returns(one.body):
                return True
            continue
        if one.text.strip().startswith("return"):
            return True
    return False


def _clause_assignments(header: str) -> Iterator[tuple[str, str]]:
    """Every assignment carried in a block header, one comma clause at a time."""
    text = header.strip()
    for keyword in ("for (", "while ", "elif ", "if ", "for "):
        text = text.removeprefix(keyword)
    for clause in _split_top(text, ", "):
        yield from _chained(clause.strip())


def _chained(text: str) -> Iterator[tuple[str, str]]:
    """``a = b = c`` as a write to ``a`` and a write to ``b``, both of ``c``."""
    parts = [one.strip() for one in _split_top(text, " = ")]
    if len(parts) < 2:
        return
    value = parts[-1]
    for target in parts[:-1]:
        yield target, value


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
        counter = _range_counter(statement.header)
        rest = statements[:position] + statements[position + 1 :]
        if (
            counter is None
            or _mentions(rest, counter)
            or _written_in(statement.body, counter)
        ):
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


def _written_in(statements: list[Statement], name: str) -> bool:
    """Whether these statements assign to this bare name."""
    return any(
        target == name for target, _value in _assignments(statements)
    )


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
            if _range_counter(one.header) == old:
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

    **A value that acts is worked out once.** `this._DN5 = i = t++` steps `t`
    one time; written as `this._DN5 = t++` and `i = t++` it steps it twice, and
    the Lab's chip rotation read as drawing every other slot. Such a chain is
    written the way JavaScript runs it: the rightmost target takes the value,
    and each one to its left takes the target beside it.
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
            if _ACTS.search(value):
                out.append(Leaf(f"{targets[-1]} = {value}"))
                out.extend(
                    Leaf(f"{target} = {source}")
                    for target, source in reversed(list(zip(targets[:-1], targets[1:], strict=True)))
                )
            else:
                out.extend(Leaf(f"{target} = {value}") for target in targets)
        else:
            out.append(statement)
    return out


#: A value whose working-out does something: a step, or a call that is not
#: plain arithmetic.
_ACTS = re.compile(
    r"\+\+|--|(?<![\w.])(?!(?:min|max|floor|ceil|round|abs|pow|sqrt|log|str|len)\()"
    r"[A-Za-z_][\w.]*\("
)


# -- pass 4: collapse an adjacent intermediate -------------------------------


def _collapse(statements: list[Statement]) -> list[Statement]:
    """`s = <expr>` then one use of `s` on the next line becomes one line.

    The 829 the survey found. Safe because the two lines are adjacent -- nothing
    changes ``s``'s value between its assignment and its single use, so folding
    the expression into that use evaluates it in the same place, once -- **and**
    because nothing after that use reads ``s`` again. Folding removes the line
    that set the name, so a later reader would be left with a name nothing
    defines, holding whatever the letter meant before.

    **That second condition is checked, not assumed.** Assuming it holds only
    while the reader is out of reach, and a `for` header that parses properly
    puts one back within it: `Spelunk.ShopUpgBonus` folds ``_ = []`` into
    ``e = _`` while the next line still assigns ``_`` into a cache field, which
    stores the boolean from four lines earlier.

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
    -- and with the Haxe cast around the use folded away, the second is left
    standing where the inliner would otherwise swallow it. Measured on 1.20b:
    **23 such lines across the corpus, every one `name = str(<a save path>)`.**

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
