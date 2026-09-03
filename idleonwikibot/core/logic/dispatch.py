"""Find the named branches inside the game's big logic functions.

The game keeps most of its rules in a handful of very large functions that
dispatch on a string, one named piece of logic per key::

    r._customBlock_ArbitraryCode = function (e) {
        if ("LevelReqPortals" == e) { ... }
        if ("CrystalSpawn" == e) { return ... }
    }

**The dispatch is not always a flat run of ``if`` statements, and taking it for
one loses most of the corpus.** The same chain reaches the bundle in three
shapes, all of which are one construct to a reader:

- a flat sequence of ``if``s, one per key;
- a chain of ``else if``, where each link is nested inside the link before it
  and so is not a child of the function body at all;
- a nested conditional expression --
  ``"A" == e ? ... : "B" == e ? ... : ...`` -- which is what the minifier
  produces from a chain whose arms are all values.

So a branch is looked for at any depth of the body, in an ``if`` or in a
ternary, rather than among the body's direct children.

**A branch is taken only where the dispatch key alone decides that it runs.**
Between a branch and its function body stand some number of enclosing
conditions, and each is settled against the key: a condition built only from
tests on the key -- ``"X" == e``, ``0 == e.indexOf("X")``, ``-1 != e.indexOf
("X")``, and any ``!``, ``&&`` or ``||`` over those -- has a definite answer for
a given key, with nothing left to the runtime. Chain position is the common
case: a later link is reached exactly where the earlier keys did not match.

**A condition that turns on anything else leaves the branch**
:class:`Unextractable`, **reported with its reason rather than recorded without
its guard**, which would state a conditional rule as an unconditional one. A
sequence expression is one of those, even where its last element tests the key:
its earlier elements are side effects that run before the branch does, and a
branch taken out of one would silently lose them.

**A branch here is an ``if`` or a ternary and nothing else.** The game also
writes ``"key" == e && doThing()``, which is the same thing as
``if ("key" == e) doThing()`` to a reader; those are not branches to this module
and do not reach the corpus. They carry an effect and no value, so they have
nothing a formula could show, and counting them would put rules in the corpus
that no value check could ever run. Where that changes, the shape belongs in the
walk below beside the other two rather than in a pass of its own.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.locate import Definition, find_definitions

#: How much of a guard's source a refusal quotes back. Long enough to name the
#: condition, short enough that a list of refusals stays readable.
MAX_REASON = 80

#: Node types that open a scope with parameters of their own. The dispatch key
#: is *this* function's parameter, so a nested function's body is not part of
#: the chain even where it spells the same letter.
_NESTED_FUNCTION = frozenset(
    {
        "function_expression",
        "function_declaration",
        "arrow_function",
        "method_definition",
        "generator_function",
        "generator_function_declaration",
    }
)

#: Node types whose body runs an unknown number of times.
_LOOP = frozenset(
    {"for_statement", "for_in_statement", "while_statement", "do_statement"}
)

#: What ``indexOf`` is compared against, and what that comparison means about
#: the key. The game writes a prefix test as ``0 == e.indexOf("X")`` and a
#: substring test as ``-1 != e.indexOf("X")``.
_INDEX_OF_TESTS: dict[str, Callable[[str, str], bool]] = {
    "0": lambda key, needle: key.startswith(needle),
    "-1": lambda key, needle: needle not in key,
}


@dataclass
class Branch:
    """One named piece of game logic."""

    key: str
    function: str
    body: Node
    size: int
    #: The inputs the branch reads, in order. These are the enclosing function's
    #: parameters with the first dropped -- that one is the dispatch key (`e`),
    #: already spent selecting this branch, so it is not an input to the formula.
    params: tuple[str, ...] = ()
    #: True when the body is a ternary's arm, an expression rather than a
    #: statement. The arm *is* the function's value for this key, so it renders
    #: with an explicit `return` and reads as the `if ... return` the same
    #: branch would have been written as before the minifier folded it.
    returns_expression: bool = False

    def __repr__(self) -> str:
        return f"Branch({self.function}.{self.key}, {self.size} chars)"


@dataclass(frozen=True)
class Unextractable:
    """One branch whose dispatch key is not on its own enough to run it.

    Recorded instead of the branch and never alongside it: the point is that the
    rule the bundle holds is conditional, and a corpus carrying it as an
    unconditional one would be wrong in a way no later check could see.
    """

    key: str
    function: str
    #: What stands between the branch and its function body, in the bundle's own
    #: words.
    reason: str

    def __str__(self) -> str:
        return f"{self.function}.{self.key}: {self.reason}"


@dataclass
class Dispatch:
    """What one logic function's body holds: the branches, and the refusals."""

    taken: list[Branch] = field(default_factory=list)
    refused: list[Unextractable] = field(default_factory=list)


@dataclass(frozen=True, eq=False)
class _Guard:
    """One enclosing condition, and the side of it a branch sits on."""

    #: The condition's own source, for a refusal to quote.
    reason: str
    #: The condition node, or None where the parse tree carries none.
    condition: Node | None
    #: True where the branch is on the condition's true side.
    holds: bool = True

    def inverted(self) -> _Guard:
        """The same guard as it stands on the ``else`` side of its test."""
        return _Guard(f"not {self.reason}", self.condition, not self.holds)


#: Carried into the condition of an enclosing ``if`` or ternary. A branch there
#: runs for its effect while that condition is worked out, so it is real and is
#: reported, but it cannot be taken: what surrounds it is not yet known to hold.
_IN_CONDITION = _Guard("inside a condition, evaluated for its effect", None)


def _text(node: Node, source: bytes) -> str:
    return source[node.start_byte : node.end_byte].decode("utf-8", "replace")


def _unwrapped(node: Node) -> Node:
    """A condition without the parentheses an ``if`` puts around it.

    Lets one reading serve both shapes: an ``if`` condition is a parenthesised
    expression in the parse tree and a ternary's is not.
    """
    while node.type == "parenthesized_expression":
        inner = [child for child in node.named_children if child.type != "comment"]
        if len(inner) != 1:
            return node
        node = inner[0]
    return node


def _shortened(text: str) -> str:
    collapsed = " ".join(text.split())
    if len(collapsed) <= MAX_REASON:
        return collapsed
    return collapsed[: MAX_REASON - 3] + "..."


def _string_literal(node: Node, source: bytes) -> str | None:
    if node.type != "string":
        return None
    text = _text(node, source)
    return text[1:-1] if len(text) >= 2 else None


def _index_of(node: Node, param: str, source: bytes) -> str | None:
    """The needle in ``param.indexOf("needle")``, where that is what this is."""
    if node.type != "call_expression":
        return None
    function = node.child_by_field_name("function")
    arguments = node.child_by_field_name("arguments")
    if function is None or arguments is None or function.type != "member_expression":
        return None
    obj = function.child_by_field_name("object")
    prop = function.child_by_field_name("property")
    if obj is None or prop is None:
        return None
    if _text(obj, source) != param or _text(prop, source) != "indexOf":
        return None
    args = [child for child in arguments.named_children if child.type != "comment"]
    return _string_literal(args[0], source) if len(args) == 1 else None


def _comparison(
    left: Node, right: Node, key: str, param: str, source: bytes
) -> bool | None:
    """What ``left == right`` comes to for this key, where the key settles it."""
    for first, second in ((left, right), (right, left)):
        literal = _string_literal(first, source)
        if literal is not None and _text(second, source) == param:
            return key == literal
        needle = _index_of(first, param, source)
        if needle is not None:
            test = _INDEX_OF_TESTS.get(_text(second, source))
            if test is not None:
                return test(key, needle)
    return None


def settled_by(node: Node, key: str, param: str, source: bytes) -> bool | None:
    """Whether this condition is decided by the dispatch key alone.

    Args:
        node: The condition to read.
        key: The branch key the enclosing chain would have selected.
        param: The dispatch parameter, which is the only value treated as known.
        source: The bundle, for reading node text.

    Returns:
        True or False where the key decides the condition outright, and None
        where any part of it turns on something else. A sequence expression is
        always None even where its last element tests the key: the elements
        before it are side effects that run before the branch does.
    """
    node = _unwrapped(node)
    if node.type == "unary_expression":
        operator = node.child_by_field_name("operator")
        argument = node.child_by_field_name("argument")
        if operator is None or argument is None or _text(operator, source) != "!":
            return None
        inner = settled_by(argument, key, param, source)
        return None if inner is None else not inner
    if node.type != "binary_expression":
        return None
    operator = node.child_by_field_name("operator")
    left = node.child_by_field_name("left")
    right = node.child_by_field_name("right")
    if operator is None or left is None or right is None:
        return None
    symbol = _text(operator, source)
    if symbol in {"&&", "||"}:
        first = settled_by(left, key, param, source)
        second = settled_by(right, key, param, source)
        if first is None or second is None:
            return None
        return (first and second) if symbol == "&&" else (first or second)
    if symbol not in {"==", "!=", "===", "!=="}:
        return None
    equal = _comparison(left, right, key, param, source)
    if equal is None:
        return None
    return equal if symbol.startswith("==") else not equal


def scan(definition: Definition, source: bytes) -> Dispatch:
    """Every branch of one function, and every branch a guard refuses.

    Walks the whole body rather than its direct children, so a chained
    ``else if`` and a minified ternary chain are found as readily as a flat
    ``if``. A key spelled twice in one function keeps its first spelling only:
    the second can never be reached, and recording it would put a rule in the
    corpus that the game never runs.

    Returns:
        The taken branches and the refused ones, each in source order.
    """
    if not definition.parameters:
        return Dispatch()
    param = definition.parameters[0]
    function = definition.name.removeprefix("_customBlock_")

    def key_of(condition: Node | None) -> str | None:
        """The branch key this condition tests for, where that is what it is."""
        if condition is None:
            return None
        node = _unwrapped(condition)
        if node.type != "binary_expression":
            return None
        operator = node.child_by_field_name("operator")
        left = node.child_by_field_name("left")
        right = node.child_by_field_name("right")
        if operator is None or left is None or right is None:
            return None
        if _text(operator, source) not in {"==", "==="}:
            return None
        for first, second in ((left, right), (right, left)):
            literal = _string_literal(first, source)
            if literal is not None and _text(second, source) == param:
                return literal
        return None

    def guard_for(condition: Node | None) -> _Guard:
        if condition is None:
            return _Guard("a condition the parse tree does not carry", None)
        inner = _unwrapped(condition)
        return _Guard(f"guarded by {_shortened(_text(inner, source))}", inner)

    taken: list[tuple[int, Branch]] = []
    refused: list[tuple[int, Unextractable]] = []
    seen: set[str] = set()

    def refuse(key: str, body: Node, reason: str) -> None:
        refused.append((body.start_byte, Unextractable(key, function, reason)))

    def record(
        key: str, body: Node, guards: tuple[_Guard, ...], *, expression: bool
    ) -> None:
        if key in seen:
            return
        seen.add(key)
        for guard in guards:
            if guard.condition is None:
                refuse(key, body, guard.reason)
                return
            answer = settled_by(guard.condition, key, param, source)
            if answer is None:
                refuse(key, body, guard.reason)
                return
            if answer is not guard.holds:
                refuse(key, body, f"unreachable: {guard.reason} is false here")
                return
        taken.append(
            (
                body.start_byte,
                Branch(
                    key=key,
                    function=function,
                    body=body,
                    size=body.end_byte - body.start_byte,
                    params=tuple(definition.parameters[1:]),
                    returns_expression=expression,
                ),
            )
        )

    stack: list[tuple[Node, tuple[_Guard, ...]]] = [(definition.body, ())]
    while stack:
        node, guards = stack.pop()
        if node.type in _NESTED_FUNCTION:
            continue
        if node.type in {"if_statement", "ternary_expression"}:
            condition = node.child_by_field_name("condition")
            consequence = node.child_by_field_name("consequence")
            alternative = node.child_by_field_name("alternative")
            key = key_of(condition)
            if key is not None and consequence is not None:
                record(
                    key,
                    consequence,
                    guards,
                    expression=node.type == "ternary_expression",
                )
                if alternative is not None:
                    # The next link runs exactly where this key did not match,
                    # which the key settles, so the chain carries no new guard.
                    stack.append((alternative, guards))
                continue
            guard = guard_for(condition)
            if condition is not None:
                # A chain written inside another condition still runs, for its
                # effect, while that condition is being worked out. Descending
                # is what stops those branches being missed in silence; none is
                # takeable, because the condition around them is not yet known
                # to hold.
                stack.append((condition, (*guards, _IN_CONDITION)))
            if consequence is not None:
                stack.append((consequence, (*guards, guard)))
            if alternative is not None:
                stack.append((alternative, (*guards, guard.inverted())))
            continue
        if node.type in _LOOP:
            guards = (*guards, _Guard("inside a loop, which may not reach it", None))
        stack.extend((child, guards) for child in node.children)

    return Dispatch(
        taken=[branch for _, branch in sorted(taken, key=lambda pair: pair[0])],
        refused=[item for _, item in sorted(refused, key=lambda pair: pair[0])],
    )


def branches_of(definition: Definition, source: bytes) -> list[Branch]:
    """Every branch of one function the dispatch key alone reaches, in order."""
    return scan(definition, source).taken


def unextractable_of(definition: Definition, source: bytes) -> list[Unextractable]:
    """Every branch of one function that a guard keeps out of the corpus."""
    return scan(definition, source).refused


def dispatch_by_function(tree: Tree, source: bytes) -> dict[str, Dispatch]:
    """Every string-dispatching logic function in the bundle, by short name.

    A function that yields only refusals is listed too, so a refusal is never
    lost because nothing else in that function could be extracted.
    """
    result: dict[str, Dispatch] = {}
    for definition in find_definitions(tree):
        if definition.is_data_function:
            continue
        found = scan(definition, source)
        if found.taken or found.refused:
            result[definition.name.removeprefix("_customBlock_")] = found
    return result


def logic_functions(tree: Tree, source: bytes) -> dict[str, list[Branch]]:
    """Every string-dispatching logic function in the bundle, by short name."""
    return {
        name: found.taken
        for name, found in dispatch_by_function(tree, source).items()
        if found.taken
    }


def refused_branches(tree: Tree, source: bytes) -> list[Unextractable]:
    """Every branch in the bundle a guard keeps out, across all functions."""
    return [
        item
        for found in dispatch_by_function(tree, source).values()
        for item in found.refused
    ]


def find_branch(
    tree: Tree, source: bytes, function: str, key: str
) -> Branch | None:
    """One named branch, if it exists."""
    for name, found in logic_functions(tree, source).items():
        if name.lower() != function.lower():
            continue
        for branch in found:
            if branch.key.lower() == key.lower():
                return branch
    return None
