"""Passes 4 and 5 of the peephole: collapse an adjacent intermediate, drop what is repeated or assigned to itself."""

from __future__ import annotations

from idleonwikibot.core.logic.blocks import (
    Block,
    Leaf,
    Statement,
    has_top_operator,
    is_temp,
    split_assignment,
    substitute,
    uses,
)
from idleonwikibot.core.logic.statement_facts import repeatable, uses_statement

# -- pass 4: collapse an adjacent intermediate -------------------------------


def collapse(statements: list[Statement]) -> list[Statement]:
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
        Block(s.header, collapse(s.body)) if isinstance(s, Block) else s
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
    assignment = split_assignment(current.text)
    if assignment is None:
        return None
    name, value = assignment
    if not is_temp(name) or "++" in value or "--" in value:
        return None
    target_text = nxt.text if isinstance(nxt, Leaf) else nxt.header
    if uses(target_text, name) != 1:
        return None
    if isinstance(nxt, Block) and any(uses_statement(s, name) for s in nxt.body):
        # One use in the header is not one use in the block. A body still
        # reading the name would be left with nothing defining it.
        return None
    if _read_again(rest, name):
        return None
    substituted = substitute(target_text, name, _bracket_if_needed(value))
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
            if uses_statement(statement, name):
                return True
            continue
        assignment = split_assignment(statement.text)
        if assignment is not None and assignment[0] == name:
            # Overwritten without being read on the way: everything after this
            # is about a different value.
            return uses(assignment[1], name) > 0
        if uses(statement.text, name) > 0:
            return True
    return False


def _bracket_if_needed(value: str) -> str:
    """Parenthesise a folded expression when its top level has an operator.

    ``s = a + b`` folded into ``x * s`` must become ``x * (a + b)``, not
    ``x * a + b``. A bare path or a single call needs nothing.
    """
    return f"({value})" if has_top_operator(value) else value


# -- pass 5: drop dead self-assignments --------------------------------------


def drop_self_assign(statements: list[Statement]) -> list[Statement]:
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
            out.append(Block(statement.header, drop_self_assign(statement.body)))
            continue
        assignment = split_assignment(statement.text)
        if assignment is not None and assignment[0] == assignment[1]:
            continue
        out.append(statement)
    return out





def drop_repeats(statements: list[Statement]) -> list[Statement]:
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
            out.append(Block(statement.header, drop_repeats(statement.body)))
            continue
        previous = out[-1] if out and not isinstance(out[-1], Block) else None
        if (
            previous is not None
            and previous.text.strip() == statement.text.strip()
            and repeatable(statement.text)
        ):
            continue
        out.append(statement)
    return out



