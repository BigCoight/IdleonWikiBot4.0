"""Read a `hasOwnProperty` guard as the question it is actually asking.

The compiler has no `in` operator, so "does this object have this key" is
spelled `Object.prototype.hasOwnProperty.call(X, "K")`. On an ordinary container
that is a membership test and reads as one. On the developer's cache it asks
something else entirely -- *has this been worked out yet* -- and 55 of the
corpus's 65 guarded rules are on the cache (decision 65). Rendering those as a
membership test is technically correct and tells the reader the wrong thing,
which is the failure this project cares about most.

**This is the one notation transform that is not done at the parse tree**, and
the reason is measured rather than aesthetic. The compiler parks the container
in a temporary -- `e = cache.DNSM` ... `hasOwnProperty(e, "K")` -- so at the tree
the container is `e` and nothing can tell a cache from a save attribute. It runs
after `simplify`'s de-alias pass, by which point the container is `cache.DNSM`
and the question answers itself.

Doing it at the tree and re-classifying here afterwards was rejected: two places
would decide one thing, and a membership test produced by an `.indexOf` would be
indistinguishable from one produced by a guard, so the second pass could rewrite
the wrong one.
"""

from __future__ import annotations

from idleonwikibot.core.logic.blocks import Block, Leaf, Statement, _split_top

#: How the compiler spells "does this object have this key". It is a literal
#: string in text this project generated itself, so locating one is exact rather
#: than a pattern match that might be wrong.
_OWN_PROPERTY = "Object.prototype.hasOwnProperty.call("

#: The prefix marking the developer's cache, from `logic.rewrite_base`. Repeated
#: rather than imported: this pass reads rendered text and knows nothing else
#: about the rewriter.
_CACHE = "cache."

#: Where a container path starts. A guard on one of these is answered from the
#: path itself; a guard on anything else is answered from what the name holds.
_ROOTS = ("save.", "cache.", "CustomLists.", "CustomMaps.")


def _bound(statement: Statement, bindings: dict[str, str]) -> None:
    """Record, or clear, what a bare name is holding after this statement.

    Cleared on reassignment as carefully as it is set. `SushiStuff.UniqueSushi`
    gives `e` the cache and then gives the same `e` a loop bound, and a guard
    below the second one is not asking about the cache any more.
    """
    if not isinstance(statement, Leaf):
        return
    parts = _split_top(statement.text, " = ")
    if len(parts) != 2:
        return
    name, value = parts[0].strip(), parts[1].strip()
    if not name.isidentifier():
        return
    if value.startswith(_ROOTS):
        bindings[name] = value
    else:
        bindings.pop(name, None)


def property_guards(statements: list[Statement]) -> list[Statement]:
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
    return _guarded(statements, {})


def _guarded(
    statements: list[Statement], bindings: dict[str, str]
) -> list[Statement]:
    """The pass proper, carrying what each temporary is currently holding.

    The de-aliaser cannot always substitute the temporary away. It refuses when
    a name is given two different things -- `SushiStuff.UniqueSushi` gives `e`
    the cache and then a loop bound -- and that refusal is what stopped twelve
    branches being emptied, so it stays. But it left the guard reading
    `hasOwnProperty(e, "UNQ_sushi")`, with nothing here able to tell a cache
    from a save attribute, and 9 cache probes came out as membership tests: the
    wording decision 65 exists to avoid, because it says *does this key exist*
    where the game is asking *has this been worked out yet*.

    So the guard looks up what the name is holding, which is what a reader does
    with the line above. Still one decision in one place -- this pass is the
    only thing that classifies a guard -- and it is made with the information
    the reader has.
    """
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Block):
            out.append(
                Block(
                    _read_guards(statement.header, bindings),
                    _guarded(statement.body, dict(bindings)),
                )
            )
        else:
            out.append(Leaf(_read_guards(statement.text, bindings)))
        _bound(statement, bindings)
    return out


def _read_guards(line: str, bindings: dict[str, str] | None = None) -> str:
    """Every property guard in one line, rewritten. Others are left alone."""
    bindings = {} if bindings is None else bindings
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
        # `!` is how the bundle writes it; `not ` is how this project's own
        # `||`-in-statement-position handler writes it, and both are the same
        # negation. Without the second, a memoisation guard came out
        # `if not cache.DNSM.TotKngdSt is set:` -- the machine's negation rather
        # than the `is not set` Task 11's decision B settled on.
        before = line[:start]
        negated = before.endswith("!")
        worded = not negated and before.endswith("not ")
        head = before[:-1] if negated else before[:-4] if worded else before
        negated = negated or worded
        container, key = arguments[0].strip(), arguments[1].strip()
        # A guard on a bare temporary asks about whatever the temporary holds.
        container = bindings.get(container, container)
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

