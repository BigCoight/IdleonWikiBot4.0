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
its guard**, which would state a conditional rule as an unconditional one.

**A condition can also carry statements, and those are kept rather than
refused.** The minifier folds the statement before an ``if`` into its condition
with the comma operator, and a sequence's value is its last element -- so the
test is that element and the rest are side effects that ran on the way in.
:func:`_effects_and_test` splits them at the top of the walk, the branch is
taken on the test alone, and the statements ride down to it as
:attr:`Branch.prelude` and are rendered in front of its formula. Reading the
whole sequence as the test was the earlier answer to the same worry and refused
33 branches in seven functions that then had no rules at all.

**A branch here is an ``if`` or a ternary and nothing else.** The game also
writes ``"key" == e && doThing()``, which is the same thing as
``if ("key" == e) doThing()`` to a reader; those are not branches to this module
and do not reach the corpus. They carry an effect and no value, so they have
nothing a formula could show, and counting them would put rules in the corpus
that no value check could ever run. Where that changes, the shape belongs in the
walk below beside the other two rather than in a pass of its own.

**A function that dispatches on nothing is one rule, and the rule is the
function.** Most of the game's blocks have no chain in them at all: they take
their arguments and compute an answer. There is no key to name such a rule by,
so it takes the function's own name, and **every parameter is an input** --
nothing was spent selecting a branch. See :func:`whole_function`.

**That mode is gated on the author's own marker and not on shape**, which is the
one place in this pipeline where it is. A chain is recognisable -- a string
tested against a parameter is a shape and nothing else has it -- but *"the whole
function"* is not: every function in the bundle returns something, so shape
cannot separate a rule from a helper, an engine call or the minifier's own
plumbing. ``_customBlock_`` is the game's statement that the function is one of
its blocks, and it is the only boundary here that is not arbitrary.

**A function that computes no answer is not a rule, and the 683 of them stay
out.** The bundle holds 697 that return nothing -- 66 marked blocks, 463
``_event_*`` and 168 ``_customEvent_*`` -- and 14 are already here because they
hold a string chain, which is a separate test and has never been about
returning. The rest are runs of engine calls: they spawn, drop, draw and play a
sound. Nothing this project has can check one. The value check runs a rule
against the game's own answer and needs a return, and the changelog reports
arithmetic that changed. Rendering them is not a matter of lifting the gate
either -- the simplifier is built for an expression, and two thirds of the
output would state the minifier's own temporaries as though they were the
game's.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.locate import (
    Definition,
    find_definitions,
    find_property_definitions,
)

#: How much of a guard's source a refusal quotes back. Long enough to name the
#: condition, short enough that a list of refusals stays readable.
MAX_REASON = 80

#: The prefix the game's own script layer puts on a block. It is what makes a
#: function eligible to be one rule whole, and it is stripped from the name the
#: corpus prints.
MARKER = "_customBlock_"

#: What the game calls a handler attached to an actor. These are written as
#: object properties rather than assignments, so they are found by
#: :func:`extract.locate.find_property_definitions`, and they are walked for a
#: chain like any other logic function.
#:
#: **Nothing else written as a property is walked.** The bundle holds 7,663 such
#: functions and the rest are the engine's own -- ``handleTouch``,
#: ``addEventListener``, ``assemble``, ``__onKey`` -- which do dispatch on
#: strings, of touch phases and device events. They would render as rules and
#: they are not the game's.
HANDLER = ("_event_", "_customEvent_")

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
    #: parameters with the dispatch key dropped -- that one is already spent
    #: selecting this branch, so it is not an input to the formula. **A whole
    #: function keeps all of them**, because nothing was spent.
    params: tuple[str, ...] = ()
    #: True when the body is a ternary's arm, an expression rather than a
    #: statement. The arm *is* the function's value for this key, so it renders
    #: with an explicit `return` and reads as the `if ... return` the same
    #: branch would have been written as before the minifier folded it.
    returns_expression: bool = False
    #: Side effects the minifier folded into a guard's comma-sequence, in the
    #: order they run. They run on the way to this branch, so a rendering that
    #: dropped them would state the branch's arithmetic without the assignment
    #: that set up one of its terms. See :func:`_effects_and_test`.
    prelude: tuple[Node, ...] = ()
    #: True where this is the whole function rather than a branch of it. Such a
    #: rule has no dispatch key, so :attr:`key` is the function's own name and
    #: :attr:`params` holds every parameter. See :func:`whole_function`.
    whole: bool = False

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


def _effects_and_test(node: Node) -> tuple[tuple[Node, ...], Node]:
    """A condition's side effects, and the expression its value actually is.

    The minifier folds a statement into the condition after it with the comma
    operator, so ``DummyList2 = i; if ("NPCshop" == e)`` reaches the bundle as
    ``if ((DummyList2 = i, "NPCshop" == e))``. **A sequence's value is its last
    element**, so the test is that element and everything before it is a side
    effect -- one that runs on the way to *both* arms, not only the true one.

    Splitting them here is what lets the branch be taken **and** the effect be
    kept: the effects ride down to the branch as its :attr:`Branch.prelude` and
    are rendered as the statements they were written as. Reading the whole
    sequence as the test instead refuses the branch, which on 1.21 is 33
    branches in seven functions that then render nothing at all -- `AFKgains`'s
    MINING and CHOPPIN among them.
    """
    effects: list[Node] = []
    current = _unwrapped(node)
    while current.type == "sequence_expression":
        parts = [child for child in current.named_children if child.type != "comment"]
        if not parts:
            break
        for part in parts[:-1]:
            # A sequence the parser nested to the left arrives as a sequence in
            # this position; flattening it keeps the effects one per statement.
            nested, last = _effects_and_test(part)
            effects.extend(nested)
            effects.append(last)
        current = _unwrapped(parts[-1])
    return tuple(effects), current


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
        where any part of it turns on something else.

    A guard reaching here has already had any comma-sequence split off it by
    :func:`_effects_and_test`, so ``node`` is the expression the condition's
    value is. One nested inside an ``&&`` is not split and is None, which is
    right: its effects are conditional on the operand before it.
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

    **The dispatch key is the parameter the branches test, and that is not
    always the first one.** ``NotateNumber(number, "Whole")`` keys on its
    second argument and ``GrowImgInstREAL`` on its fifth; read the first
    parameter as the key and neither has a single branch in it.

    Which parameter it is, is settled by trying each and keeping the one that
    explains the most branches -- **measured against this same walk, not by
    counting string tests in the body**. `PetStuff` dispatches on ``e`` for 29
    keys and has more ``"..." == t`` tests than ``"..." == e``, because its
    branches dispatch again on ``t`` inside their own bodies; counting would
    move its key and lose all 29.

    Where no parameter yields a branch the first is read, so a function that
    renders nothing still reports its refusals against the argument a reader
    would expect to be the key.

    Returns:
        The taken branches and the refused ones, each in source order.
    """
    if not definition.parameters:
        return Dispatch()
    best = Dispatch()
    for candidate in definition.parameters:
        found = _scan_on(definition, source, candidate)
        if len(found.taken) > len(best.taken):
            best = found
    if best.taken:
        return best
    return _scan_on(definition, source, definition.parameters[0])


def _scan_on(definition: Definition, source: bytes, param: str) -> Dispatch:
    """:func:`scan`, reading one named parameter as the dispatch key.

    Walks the whole body rather than its direct children, so a chained
    ``else if`` and a minified ternary chain are found as readily as a flat
    ``if``. A key spelled twice in one function keeps its first spelling only:
    the second can never be reached, and recording it would put a rule in the
    corpus that the game never runs.

    Returns:
        The taken branches and the refused ones, each in source order.
    """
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
        key: str,
        body: Node,
        guards: tuple[_Guard, ...],
        prelude: tuple[Node, ...],
        *,
        expression: bool,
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
                    # Every parameter but the key. The key is already spent
                    # selecting this branch, so it is not an input to the
                    # formula -- and which one it is, is what `scan` decided.
                    params=tuple(p for p in definition.parameters if p != param),
                    returns_expression=expression,
                    prelude=prelude,
                ),
            )
        )

    stack: list[tuple[Node, tuple[_Guard, ...], tuple[Node, ...]]] = [
        (definition.body, (), ())
    ]
    while stack:
        node, guards, prelude = stack.pop()
        if node.type in _NESTED_FUNCTION:
            continue
        if node.type in {"if_statement", "ternary_expression"}:
            condition = node.child_by_field_name("condition")
            consequence = node.child_by_field_name("consequence")
            alternative = node.child_by_field_name("alternative")
            effects: tuple[Node, ...] = ()
            test: Node | None = None
            if condition is not None:
                effects, test = _effects_and_test(condition)
            # A comma-sequence's effects run while the condition is worked out,
            # so they have happened whichever arm is taken. Both inherit them.
            below = (*prelude, *effects)
            key = key_of(test)
            if key is not None and consequence is not None:
                record(
                    key,
                    consequence,
                    guards,
                    below,
                    expression=node.type == "ternary_expression",
                )
                if alternative is not None:
                    # The next link runs exactly where this key did not match,
                    # which the key settles, so the chain carries no new guard.
                    stack.append((alternative, guards, below))
                continue
            guard = guard_for(test)
            if condition is not None:
                # A chain written inside another condition still runs, for its
                # effect, while that condition is being worked out. Descending
                # is what stops those branches being missed in silence; none is
                # takeable, because the condition around them is not yet known
                # to hold.
                stack.append((condition, (*guards, _IN_CONDITION), prelude))
            if consequence is not None:
                stack.append((consequence, (*guards, guard), below))
            if alternative is not None:
                stack.append((alternative, (*guards, guard.inverted()), below))
            continue
        if node.type in _LOOP:
            guards = (*guards, _Guard("inside a loop, which may not reach it", None))
        stack.extend((child, guards, prelude) for child in node.children)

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


def returns_a_value(body: Node) -> bool:
    """Whether this function body computes an answer of its own.

    **Own level only.** A ``return`` inside a nested function is that
    function's value and not this one's, and the difference is the whole
    measurement: every value-returning ``return`` in the game's 631 event
    definitions sits inside a ``runLater`` callback, so counting them makes an
    event that only spawns and draws look like a rule.

    A bare ``return`` is not a value. It is an early exit from a run of side
    effects, which is the thing this is asked to tell apart.
    """
    stack: list[tuple[Node, bool]] = [(child, False) for child in body.children]
    while stack:
        node, nested = stack.pop()
        if node.type in _NESTED_FUNCTION:
            nested = True
        if node.type == "return_statement":
            if not nested and any(
                child.type != "comment" for child in node.named_children
            ):
                return True
            continue
        stack.extend((child, nested) for child in node.children)
    return False


def whole_function(definition: Definition) -> Branch:
    """The function itself as one rule, for a function with no chain in it.

    A function with one body has no branch to name, so the rule is the
    function: the key is the function's own name, and **every parameter is an
    input**, because nothing was spent selecting anything.

    The caller decides eligibility. This builds the branch and does not check
    that the function has no chain -- one that has is extracted branch by
    branch, and rendering it whole as well would put the same code in the
    corpus twice under two names.
    """
    return Branch(
        key=definition.name.removeprefix(MARKER),
        function=definition.name.removeprefix(MARKER),
        body=definition.body,
        size=definition.body.end_byte - definition.body.start_byte,
        params=definition.parameters,
        whole=True,
    )


def dispatch_by_function(tree: Tree, source: bytes) -> dict[str, Dispatch]:
    """Every logic function in the bundle the corpus can render, by short name.

    Three kinds reach the result. A function whose body dispatches on a string
    yields one branch per key. A function marked ``_customBlock_`` that
    dispatches on nothing and returns a value yields itself, as one rule --
    see :func:`whole_function`. A function that yields only refusals is listed
    too, so a refusal is never lost because nothing else in it could be
    extracted.

    **The event definitions are walked as well, and today none of them yields
    anything.** They are object properties rather than assignments, so
    :func:`extract.locate.find_property_definitions` is what finds them; their
    parameter is an event code compared numerically (``5 == e``) and never a
    string, and none of them returns a value. Walking them anyway is what makes
    that a covered case rather than a blind spot: the build that gives one a
    string chain has it rendered without anybody noticing the gap first.

    **A name the bundle defines twice keeps the definition with a chain in it.**
    ``_customBlock_GiveItem`` is the only one on 1.21 and neither of its two
    bodies has one, so it keeps the first.
    """
    handlers = [
        definition
        for definition in find_property_definitions(tree)
        if definition.name.startswith(HANDLER)
    ]
    result: dict[str, Dispatch] = {}
    for definition in [*find_definitions(tree), *handlers]:
        marked = definition.name.startswith(MARKER)
        # A zero-argument function is a data section and is not scanned -- but a
        # marked one is a block that happens to read everything it needs from
        # the save, and `CritChance`, `PlayerHPmax` and fourteen others are
        # exactly that.
        if definition.is_data_function and not marked:
            continue
        found = scan(definition, source)
        if not found.taken and marked and returns_a_value(definition.body):
            found = Dispatch(taken=[whole_function(definition)], refused=found.refused)
        if not (found.taken or found.refused):
            continue
        name = definition.name.removeprefix(MARKER)
        standing = result.get(name)
        chain = bool(found.taken) and not found.taken[0].whole
        if standing is not None and standing.taken and not chain:
            continue
        result[name] = found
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
