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

from idleonwikibot.core.logic.blocks import (
    Block,
    Leaf,
    Statement,
    apply_aliases,
    is_container_path,
    is_temp,
    names_in,
    split_assignment,
    split_top,
)
from idleonwikibot.core.logic.statement_facts import assignments, repeatable

# -- pass 1: de-alias --------------------------------------------------------


def dealias(statements: list[Statement]) -> list[Statement]:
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
            header = apply_aliases(statement.header, aliases)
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
        assignment = split_assignment(statement.text)
        if assignment is not None and is_temp(assignment[0]):
            target, value = assignment
            resolved = apply_aliases(value, aliases)
            if is_container_path(resolved) and settled.get(target) == resolved:
                # `e = save.DNSM`: record it and drop the line. Every later use of
                # `e` becomes the path itself.
                aliases[target] = resolved
                continue
            # The alias name has been reassigned to a computed value, so it no
            # longer stands for a container; forget it and keep the line.
            aliases.pop(target, None)
        out.append(Leaf(apply_aliases(statement.text, aliases)))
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
    for target, value in assignments(statements):
        if is_temp(target):
            values.setdefault(target, set()).add(value)
    return {
        name: next(iter(seen))
        for name, seen in values.items()
        if len(seen) == 1 and is_container_path(next(iter(seen)))
    }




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






def drop_dead_stores(statements: list[Statement]) -> list[Statement]:
    """Remove an assignment overwritten at the same level before any read.

    `e = save.DNSM` followed by `e = Talent(3) + 1` writes a value nothing ever
    sees. Dropping it is safe whatever the two values are, which is why it is
    its own rule rather than a case of the aliasing above -- and it is what
    keeps the aliaser's new caution from costing tidiness.
    """
    out: list[Statement] = []
    for index, statement in enumerate(statements):
        if isinstance(statement, Block):
            out.append(Block(statement.header, drop_dead_stores(statement.body)))
            continue
        found = split_assignment(statement.text)
        if (
            found is not None
            and is_temp(found[0])
            # The store is dead; the *call* on its right is not. A
            # `_customBlock_` writes to the game's cache, so dropping the line
            # would drop that write -- the same guard `drop_repeats` uses.
            and repeatable(statement.text)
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
        found = split_assignment(statement.text)
        if found is not None and found[0] == name:
            # `_ = _ + 1` overwrites *and* reads, so the earlier value is what
            # it is built from and dropping it would drop that.
            return name not in names_in(found[1])
        if name in names_in(statement.text):
            return False
    return False

#: A value whose working-out does something: a step, or a call that is not
#: plain arithmetic.
_ACTS = re.compile(
    r"\+\+|--|(?<![\w.])(?!(?:min|max|floor|ceil|round|abs|pow|sqrt|log|str|len)\()"
    r"[A-Za-z_][\w.]*\("
)

# -- pass 3: split chained assignments ---------------------------------------


def split_chains(statements: list[Statement]) -> list[Statement]:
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
            out.append(Block(statement.header, split_chains(statement.body)))
            continue
        parts = split_top(statement.text, " = ")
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
