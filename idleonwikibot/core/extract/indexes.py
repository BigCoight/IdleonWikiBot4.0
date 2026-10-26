"""Every way the game reaches a numbered save slot, and every way it does not.

:mod:`extract.writes` reaches a slot written ``getGameAttribute("Holes")[11]``
and nothing else. Measured on 1.20d that is **38,961 of 49,536 subscripts on a
save container -- 78.7%**, and the missing fifth is not a long tail of oddities:
``save.TowerInfo`` is written fourteen times and **once** with a literal index,
so the container holding every tower's level looked, to the only code that
inspects it, like a container the game reads and never writes.

This module reaches two more ways and says plainly that the rest are out of
reach.

**A loop fixes its variable, so the slots it walks are countable.** ``for (s = 0;
9 > s;) … getGameAttribute("TowerInfo")[54 + s] = -1`` writes nine slots, and
which nine is arithmetic rather than inference. The bound has to be a literal,
the index has to evaluate to a whole number for every value the loop takes, and
:func:`evaluate` returns ``None`` the moment it meets anything it cannot fold --
a member, a call the game defines, another container's contents. **Refusing is
the common case and the important one**: 4,934 computed subscripts sit inside a
loop and 584 of them resolve, so nine in ten of what looks tractable is not, and
a resolver that guessed at the rest would write slot numbers that are
indistinguishable from the ones it worked out.

**A local can hold a container.** ``var v = getGameAttribute("Holes"); v[11] = 3``
never names the container at the write. The binding is followed to the *nearest
preceding* one in the same function, and where one name is rebound to a second
container inside one function -- **622 of 2,555 on 1.20d, because the minifier
reuses its temporaries** -- the later uses take the later binding and nothing is
attributed across a rebinding.

## What is out of reach, and it is stated rather than left silent

``getGameAttribute("MonsterHP")[0 | this._MonsterID]`` picks a slot that exists
only while the game runs. No amount of reading the bundle says which one, and
the honest answer is that this method does not reach it -- 266 of the 273 writes
to ``MonsterAlive`` are that shape. So an index built from a member, a call, or
another container's contents is **declined with a reason and counted**, and the
count is what makes "78.7% is not the ceiling, 87.9% is" a measurement rather
than a hope.

``engine.gameAttributes.h.X`` is the third path the brief expected to find slots
down, and it holds none: all **14,206** of its sites on 1.20d assign the *whole*
container -- it is ``setGameAttribute`` with the call inlined -- and not one is
subscripted. That is a decline with a number behind it, and it is recorded here
because the next reader will think of it again.
"""

from __future__ import annotations

from bisect import bisect_right
from collections.abc import Iterator
from dataclasses import dataclass, field
from enum import StrEnum

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.nodes import own_text
from idleonwikibot.core.extract.save_keys import GAME_ATTRIBUTE
from idleonwikibot.core.extract.writes import (
    Slot,
    SlotWrite,
    attribute_of,
    function_name,
    write_at,
)

#: Node types that introduce a function, and so a scope a local belongs to.
FUNCTIONS = frozenset(
    {
        "function_expression",
        "arrow_function",
        "function_declaration",
        "method_definition",
    }
)

#: Calls whose value is their argument, as far as a slot number is concerned.
#: Haxe writes one of these round nearly every index, and refusing to look
#: through them would decline the majority of the loops this module exists for.
TRANSPARENT = frozenset({"floor", "round", "ceil", "asNumber", "asInt"})

#: How far a loop may run before its slots stop being worth enumerating. A
#: `for (i = 0; 100000 > i;)` over a save container is walking something other
#: than a fixed set of named slots, and writing a hundred thousand rows into the
#: universe would drown every slot anybody could name.
WIDEST_LOOP = 512


class Shape(StrEnum):
    """What kind of expression chooses the slot, in the order this asks.

    The order is the classification: an index that reads another container is
    that whatever else it also does, and the arithmetic around it is not what
    makes it unreachable.
    """

    #: ``X[5]``. The only shape :mod:`extract.writes` ever reached.
    LITERAL = "literal"
    #: ``X[getGameAttribute("CurrentMap")]`` -- the slot number is itself a save
    #: value, so it exists only while the game runs.
    SAVE_VALUE = "reads a save value"
    #: ``X[i]``, and ``X[9 + i]`` and ``X[2 * i - 1]`` beside it.
    VARIABLE = "a variable"
    #: ``X[this._DN1]`` -- a field of the running scene.
    FIELD = "a field or an element"
    #: ``X[randomInt(0, 9)]``.
    CALL = "a call"


@dataclass
class Reach:
    """How many subscripts of each shape there are, and how many were resolved.

    Kept as one object because the two halves are only meaningful together:
    "resolved 584" says nothing without the 4,934 it is out of, and a table of
    shapes with no resolved column cannot say whether following a shape was
    worth anything.
    """

    #: Every first-level subscript on a save container, by shape.
    seen: dict[Shape, int] = field(default_factory=dict)
    #: Of those, the ones this module turned into concrete slot numbers.
    resolved: dict[Shape, int] = field(default_factory=dict)
    #: Why a subscript that is not a literal was left alone, by reason.
    declined: dict[str, int] = field(default_factory=dict)

    def saw(self, shape: Shape) -> None:
        self.seen[shape] = self.seen.get(shape, 0) + 1

    def resolve(self, shape: Shape) -> None:
        self.resolved[shape] = self.resolved.get(shape, 0) + 1

    def decline(self, reason: str) -> None:
        self.declined[reason] = self.declined.get(reason, 0) + 1

    @property
    def total(self) -> int:
        return sum(self.seen.values())

    @property
    def reached(self) -> int:
        """Literal subscripts and resolved ones together."""
        return self.seen.get(Shape.LITERAL, 0) + sum(self.resolved.values())


#: A container and the first and last slot of a run: ``("TowerInfo", 9, 17)``.
type Span = tuple[str, int, int]


@dataclass
class Indirect:
    """Every slot reached other than by a literal index, and what it cost.

    **A loop's slots are a span, and the span is what a reader meets.** The
    deciphered rule says ``save.TowerInfo[9 + t]`` under a loop header saying it
    walks ``[9..17]``; it never says ``save.TowerInfo[13]``. So the runs are kept
    apart from the writes: the writes say the game puts something in those slots,
    which is what the write inference needs, and the run is the subject a name
    can be attached to.
    """

    #: Writes, in the same shape :func:`extract.writes.find_slot_writes` returns
    #: them, so a caller cannot tell which route found one. What route found a
    #: slot is a fact about this module, not about the slot.
    writes: list[SlotWrite] = field(default_factory=list)
    #: How often each slot is read this way.
    reads: dict[Slot, int] = field(default_factory=dict)
    #: Each run of slots a loop walks, and how many sites walk it. One bracket
    #: deep only: a run of rows *and* columns at once is a grid, and neither the
    #: schema that records a span nor the loop header that prints one can say it.
    spans: dict[Span, int] = field(default_factory=dict)
    #: Per run, the functions whose bodies walk it and how many sites each.
    #: The developer's own word for the occasion -- `_customBlock_`
    #: `WhenUPressPlayButton`, `_event_Forge` -- and the only thing in the
    #: bundle that says anything about a run of slots in English. Measured on
    #: 1.20d, 126 of the 204 runs have one and 78 sit only in `init` or an
    #: anonymous function, which is why it is kept per run rather than assumed.
    span_functions: dict[Span, dict[str, int]] = field(default_factory=dict)
    reach: Reach = field(default_factory=Reach)


def walk(node: Node) -> Iterator[Node]:
    """Every node under this one, with an explicit stack.

    Recursion blows Python's limit on this bundle, which is the same reason
    :func:`extract.locate.find_definitions` walks this way.
    """
    stack = [node]
    while stack:
        current = stack.pop()
        stack.extend(current.children)
        yield current


def peel(node: Node) -> Node:
    """The expression inside its parentheses and its Haxe integer casts.

    ``9 + t | 0`` is ``9 + t`` truncated to an integer, and ``0 | e`` is the same
    thing written the other way round. The compiler puts one round almost every
    index, so a reader comparing two index expressions -- which is what the
    paired-index route does -- compares the cast and not the arithmetic unless
    this comes off first.
    """
    while True:
        if node.type == "parenthesized_expression":
            inside = [child for child in node.named_children if child.type != "comment"]
            if len(inside) == 1:
                node = inside[0]
                continue
        if node.type == "binary_expression":
            operator = node.child_by_field_name("operator")
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            if operator is not None and own_text(operator) == "|" and left and right:
                if right.type == "number" and own_text(right) == "0":
                    node = left
                    continue
                if left.type == "number" and own_text(left) == "0":
                    node = right
                    continue
        return node


def unwrap(node: Node) -> Node:
    """:func:`peel`, and the calls whose value is their only argument as well.

    ``Math.round(455 + t)`` chooses the same slot as ``455 + t`` and the game
    writes one round most of its indexes, so a comparison of two index
    expressions that stops at :func:`peel` compares the wrapper. Measured on
    1.20d, leaving ``round`` on turns 146 of the 163 index expressions that look
    unrelated to the call beside them back into an offset from it, and every one
    of those 146 is a pairing the route should keep.

    Only the calls in :data:`TRANSPARENT`, and only with one argument: ``floor``
    of a sum is that sum as far as a whole-numbered slot goes, and anything the
    game defines is a value this cannot see through.
    """
    while True:
        bare = peel(node)
        if bare.type == "call_expression":
            function = bare.child_by_field_name("function")
            arguments = bare.child_by_field_name("arguments")
            if function is not None and arguments is not None:
                given = [
                    child
                    for child in arguments.named_children
                    if child.type != "comment"
                ]
                if len(given) == 1 and own_text(function).rsplit(".", 1)[-1] in TRANSPARENT:
                    node = given[0]
                    continue
        if (bare.start_byte, bare.end_byte) == (node.start_byte, node.end_byte):
            return bare
        node = bare


def shape_of(index: Node) -> Shape:
    """Which kind of expression chooses this slot."""
    bare = peel(index)
    if bare.type == "number":
        return Shape.LITERAL
    if GAME_ATTRIBUTE in own_text(bare):
        return Shape.SAVE_VALUE
    if any(node.type == "identifier" for node in walk(bare)):
        if bare.type in ("member_expression", "subscript_expression"):
            return Shape.FIELD
        if bare.type == "call_expression":
            return Shape.CALL
        return Shape.VARIABLE
    return Shape.FIELD


def evaluate(node: Node, bound: dict[str, int]) -> int | None:
    """The whole number this expression is under ``bound``, or ``None``.

    Returns ``None`` for anything it cannot fold, and that is the whole design:
    a slot number produced by guessing at one operand is indistinguishable, in
    the file it ends up in, from one that was worked out. Division truncates
    because the game's own ``floor`` is what wraps it.
    """
    kind = node.type
    if kind == "parenthesized_expression":
        inside = [child for child in node.named_children if child.type != "comment"]
        return evaluate(inside[0], bound) if len(inside) == 1 else None
    if kind == "number":
        written = own_text(node)
        return int(written) if written.isdigit() else None
    if kind == "identifier":
        return bound.get(own_text(node))
    if kind == "update_expression":
        # `e++` is `e` here: the increment happens after the value is taken, and
        # a prefix `++e` is refused by the caller rather than reasoned about.
        argument = node.child_by_field_name("argument")
        return evaluate(argument, bound) if argument is not None else None
    if kind == "unary_expression":
        return _unary(node, bound)
    if kind == "binary_expression":
        return _binary(node, bound)
    if kind == "call_expression":
        return _transparent_call(node, bound)
    return None


def _unary(node: Node, bound: dict[str, int]) -> int | None:
    operator = node.child_by_field_name("operator")
    argument = node.child_by_field_name("argument")
    if operator is None or argument is None:
        return None
    value = evaluate(argument, bound)
    if value is None:
        return None
    written = own_text(operator)
    if written == "-":
        return -value
    return value if written == "+" else None


def _binary(node: Node, bound: dict[str, int]) -> int | None:
    operator = node.child_by_field_name("operator")
    left = node.child_by_field_name("left")
    right = node.child_by_field_name("right")
    if operator is None or left is None or right is None:
        return None
    written = own_text(operator)
    if written == "|":
        if right.type == "number" and own_text(right) == "0":
            return evaluate(left, bound)
        if left.type == "number" and own_text(left) == "0":
            return evaluate(right, bound)
        return None
    first = evaluate(left, bound)
    second = evaluate(right, bound)
    if first is None or second is None:
        return None
    if written == "+":
        return first + second
    if written == "-":
        return first - second
    if written == "*":
        return first * second
    if written in ("/", "%") and second == 0:
        return None
    if written == "/":
        return first // second
    if written == "%":
        return first % second
    return None


def _transparent_call(node: Node, bound: dict[str, int]) -> int | None:
    """``floor(9 + t)`` is ``9 + t``; anything else the game defines is not."""
    function = node.child_by_field_name("function")
    arguments = node.child_by_field_name("arguments")
    if function is None or arguments is None:
        return None
    given = [child for child in arguments.named_children if child.type != "comment"]
    if len(given) != 1:
        return None
    if own_text(function).rsplit(".", 1)[-1] not in TRANSPARENT:
        return None
    return evaluate(given[0], bound)


@dataclass(frozen=True, slots=True)
class LoopRange:
    """A ``for`` whose variable takes a known run of whole numbers."""

    variable: str
    first: int
    #: One past the last, the way ``range`` is written.
    stop: int
    #: Names inside the body that take the variable's value -- ``var t = e++``,
    #: which is how the compiler writes a counted loop. Without these the index
    #: mentions a name the loop header never declares and nothing resolves.
    aliases: frozenset[str] = frozenset()

    @property
    def names(self) -> frozenset[str]:
        return frozenset({self.variable}) | self.aliases

    def bindings(self) -> Iterator[dict[str, int]]:
        for value in range(self.first, self.stop):
            yield dict.fromkeys(self.names, value)


def loop_range(loop: Node) -> LoopRange | None:
    """What this ``for`` fixes its variable to, or ``None`` where nothing does.

    Both ends have to be literal. ``for (i = 0; save.Holes.length > i;)`` walks a
    run whose length is in the player's file, so the slots it reaches are
    whatever that account happens to hold -- which is not a fact about the game.
    """
    initialiser = loop.child_by_field_name("initializer")
    condition = loop.child_by_field_name("condition")
    if initialiser is None or condition is None:
        return None
    starts = _starts(initialiser)
    if not starts:
        return None
    compared = _compared(condition)
    if compared is None:
        return None
    variable, stop = compared
    if variable not in starts:
        return None
    first = starts[variable]
    if stop <= first or stop - first > WIDEST_LOOP:
        return None
    body = loop.child_by_field_name("body")
    aliases = _aliases(body, variable) if body is not None else frozenset()
    return LoopRange(variable, first, stop, aliases)


def _starts(initialiser: Node) -> dict[str, int]:
    """``{name: value}`` for every ``name = <literal>`` the header sets."""
    found: dict[str, int] = {}
    for node in walk(initialiser):
        if node.type == "variable_declarator":
            name = node.child_by_field_name("name")
            value = node.child_by_field_name("value")
        elif node.type == "assignment_expression":
            name = node.child_by_field_name("left")
            value = node.child_by_field_name("right")
        else:
            continue
        if name is None or value is None or name.type != "identifier":
            continue
        if value.type != "number" or not own_text(value).isdigit():
            continue
        found[own_text(name)] = int(own_text(value))
    return found


def _compared(condition: Node) -> tuple[str, int] | None:
    """``(variable, one past the last)`` for ``i < 9`` and ``9 > i`` alike."""
    test = condition
    if test.type == "expression_statement" and test.named_children:
        test = test.named_children[0]
    if test.type != "binary_expression":
        return None
    operator = test.child_by_field_name("operator")
    left = test.child_by_field_name("left")
    right = test.child_by_field_name("right")
    if operator is None or left is None or right is None:
        return None
    written = own_text(operator)
    if left.type == "identifier" and right.type == "number":
        if written not in ("<", "<=") or not own_text(right).isdigit():
            return None
        return own_text(left), int(own_text(right)) + (1 if written == "<=" else 0)
    if right.type == "identifier" and left.type == "number":
        if written not in (">", ">=") or not own_text(left).isdigit():
            return None
        return own_text(right), int(own_text(left)) + (1 if written == ">=" else 0)
    return None


def _aliases(body: Node, variable: str) -> frozenset[str]:
    """Names the body binds to the loop variable's current value.

    ``for (e = 0; 9 > e;) { var t = e++; … x[t] … }`` is how the compiler writes
    a counted loop, and ``t`` is the loop variable under another name. A *prefix*
    ``++e`` is not: it is the next value, and one off by one in a slot number is
    a wrong name that looks exactly like a right one.
    """
    found: set[str] = set()
    for node in walk(body):
        if node.type == "variable_declarator":
            name = node.child_by_field_name("name")
            value = node.child_by_field_name("value")
        elif node.type == "assignment_expression":
            name = node.child_by_field_name("left")
            value = node.child_by_field_name("right")
        else:
            continue
        if name is None or value is None or name.type != "identifier":
            continue
        if value.type == "identifier" and own_text(value) == variable:
            found.add(own_text(name))
            continue
        if value.type == "update_expression" and _is_postfix(value, variable):
            found.add(own_text(name))
    return frozenset(found)


def _is_postfix(update: Node, variable: str) -> bool:
    argument = update.child_by_field_name("argument")
    if argument is None or argument.type != "identifier":
        return False
    if own_text(argument) != variable:
        return False
    return bool(update.children) and update.children[0].type == "identifier"


class Locals:
    """Which container each local holds, at each point of the bundle.

    Built once and asked per use, because the alternative -- walking outwards
    from every subscript looking for a binding -- reads the same functions
    thousands of times over on a 25 MB file.

    **The nearest preceding binding wins.** The minifier reuses one temporary for
    several containers inside one function, so a name is not a container: it is a
    container between two offsets. Taking any binding of the name would attribute
    a write to whichever container happened to be bound first.
    """

    def __init__(self, tree: Tree) -> None:
        self._bound: dict[tuple[tuple[int, int], str], list[tuple[int, str]]] = {}
        self._root = (0, tree.root_node.end_byte)
        for node in walk(tree.root_node):
            if node.type == "variable_declarator":
                name = node.child_by_field_name("name")
                value = node.child_by_field_name("value")
            elif node.type == "assignment_expression":
                name = node.child_by_field_name("left")
                value = node.child_by_field_name("right")
            else:
                continue
            if name is None or value is None or name.type != "identifier":
                continue
            container = attribute_of(value)
            if container is None:
                continue
            key = (self._scopes(node)[0], own_text(name))
            self._bound.setdefault(key, []).append((node.start_byte, container))
        for bindings in self._bound.values():
            bindings.sort()

    def _scopes(self, node: Node) -> list[tuple[int, int]]:
        """The enclosing functions' extents, innermost first, then the file.

        Compared by extent rather than by identity for the reason
        :mod:`extract.writes` gives about assignment targets: tree-sitter hands
        out a fresh wrapper for the same node every time it is asked, so ``is``
        is never true and every scope would look distinct.
        """
        found: list[tuple[int, int]] = []
        current = node.parent
        while current is not None:
            if current.type in FUNCTIONS:
                found.append((current.start_byte, current.end_byte))
            current = current.parent
        found.append(self._root)
        return found

    def container_at(self, use: Node) -> str | None:
        """The container this identifier holds here, or ``None``."""
        name = own_text(use)
        for scope in self._scopes(use):
            bindings = self._bound.get((scope, name))
            if not bindings:
                continue
            offsets = [offset for offset, _ in bindings]
            at = bisect_right(offsets, use.start_byte) - 1
            # Bound only *after* this use: the value here came from somewhere
            # else, and guessing it is the later binding would attribute the use
            # to a container the code had not put in the name yet.
            return bindings[at][1] if at >= 0 else None
        return None


def find_indirect_slots(tree: Tree) -> Indirect:
    """Every slot the game reaches other than by writing a literal index.

    Returns:
        The writes and reads found, and :class:`Reach` -- the shape of every
        subscript on a save container, how many of each this resolved, and the
        reason every unresolved one was left alone. The refusals are the half
        worth reading: they say where the ceiling is instead of leaving it a
        silence.
    """
    locals_ = Locals(tree)
    found = Indirect()
    loops = _loops_by_extent(tree)
    for node in walk(tree.root_node):
        if node.type != "subscript_expression":
            continue
        if _inner_subscript(node):
            continue
        base, brackets = _chain(node)
        if base is None:
            continue
        container = attribute_of(base) or (
            locals_.container_at(base) if base.type == "identifier" else None
        )
        if container is None:
            continue
        outermost = shape_of(brackets[0]) if brackets else None
        spelled = attribute_of(base) is not None
        if spelled and outermost is not None:
            found.reach.saw(outermost)
        paths = _paths(brackets, node, loops, found.reach, spelled=spelled)
        if not paths:
            continue
        if outermost is not None and outermost is not Shape.LITERAL:
            found.reach.resolve(outermost)
        _note_span(found, container, paths, node)
        how = _how(base, over_at(loops, node), paths)
        for path in sorted(paths):
            _record(found, node, container, path, how)
    return found


def over_at(
    loops: list[tuple[int, int, LoopRange]], node: Node
) -> list[LoopRange]:
    """The countable loops this node sits inside, outermost first."""
    return [one for first, last, one in loops if first <= node.start_byte < last]


def _how(base: Node, over: list[LoopRange], paths: set[tuple[int, ...]]) -> str:
    """How a resolved slot number was arrived at, for a reader to check.

    Named in the game's own terms -- the loop variable and its bounds -- because
    a reviewer's next move is to look at that loop, and "resolved" on its own
    tells them nothing about where.
    """
    through_a_local = base.type == "identifier"
    if not over:
        return "written through a local holding the container"
    walked = sorted(path[0] for path in paths if len(path) == 1)
    run = f"{walked[0]}..{walked[-1]}" if len(walked) > 1 else ""
    fixed = ", ".join(
        f"`{one.variable}` over {one.first}..{one.stop - 1}" for one in over
    )
    where = "through a local holding the container, " if through_a_local else ""
    return f"{where}the slot number is fixed by {fixed}" + (
        f", which walks {run}" if run else ""
    )


def _note_span(
    found: Indirect, container: str, paths: set[tuple[int, ...]], node: Node
) -> None:
    """Record the run of slots one site walks, where the run is one-dimensional.

    The enclosing function is recorded with it. A run carries no name, so the
    developer's word for the place it is walked is the whole of what a reader
    has to go on, and recomputing it later would mean walking the tree again.
    """
    reached = sorted(path[0] for path in paths if len(path) == 1)
    if len(reached) < 2:
        return
    span = (container, reached[0], reached[-1])
    found.spans[span] = found.spans.get(span, 0) + 1
    where = found.span_functions.setdefault(span, {})
    name = function_name(node)
    where[name] = where.get(name, 0) + 1


def _loops_by_extent(tree: Tree) -> list[tuple[int, int, LoopRange]]:
    """Every countable loop, innermost last, so a use can find the ones over it."""
    found: list[tuple[int, int, LoopRange]] = []
    for node in walk(tree.root_node):
        if node.type != "for_statement":
            continue
        counted = loop_range(node)
        if counted is not None:
            found.append((node.start_byte, node.end_byte, counted))
    found.sort()
    return found


def _chain(node: Node) -> tuple[Node | None, list[Node]]:
    """The base of a subscript chain and its index expressions, outermost first."""
    brackets: list[Node] = []
    current: Node | None = node
    while current is not None and current.type == "subscript_expression":
        index = current.child_by_field_name("index")
        if index is None:
            return None, []
        brackets.append(index)
        current = current.child_by_field_name("object")
    brackets.reverse()
    return current, brackets


def _inner_subscript(node: Node) -> bool:
    """True when this subscript is only the object of the one outside it."""
    parent = node.parent
    if parent is None or parent.type != "subscript_expression":
        return False
    outer = parent.child_by_field_name("object")
    return (
        outer is not None
        and outer.start_byte == node.start_byte
        and outer.end_byte == node.end_byte
    )


def _paths(
    brackets: list[Node],
    node: Node,
    loops: list[tuple[int, int, LoopRange]],
    reach: Reach,
    *,
    spelled: bool,
) -> set[tuple[int, ...]]:
    """Every slot this access reaches, or an empty set with a reason recorded.

    Args:
        spelled: Whether the container is named at the access itself. A chain of
            literals on a spelled container is not this module's business --
            :mod:`extract.writes` already has it, and reaching it twice would
            double every count the two are added into. A chain of literals on a
            *local* is nobody else's: ``v[11] = 3`` names no container at all.
    """
    computed = [one for one in brackets if shape_of(one) is not Shape.LITERAL]
    if not computed:
        if spelled:
            return set()
        return {tuple(int(own_text(one)) for one in brackets)}
    if len(computed) > 1:
        # Two brackets moving at once is a loop over rows inside a loop over
        # columns, and what it walks is a grid. `save.Research[i][j]` resolves to
        # 880 cells, none of which is a subject anybody can name: what has a
        # meaning there is the row, or the column, and the pass cannot tell
        # which. Recording all 880 would bury the 227 slots the atlas can name
        # under cells nothing will ever say anything about.
        reach.decline("two of the brackets move, so the access walks a grid")
        return set()
    over = over_at(loops, node)
    if not over:
        reach.decline("the subscript is not inside a loop that fixes anything")
        return set()
    names = frozenset[str]().union(*(counted.names for counted in over))
    if not any(
        own_text(inside) in names
        for one in brackets
        for inside in walk(one)
        if inside.type == "identifier"
    ):
        reach.decline("the index does not mention a variable the loop fixes")
        return set()
    # An index mentioning two enclosing loops' variables is fixed by both, so
    # every combination has to fold or the whole access is refused. One bracket
    # that will not fold makes the slot number a guess, and a guessed slot
    # number is indistinguishable in the file from one that was worked out.
    found: set[tuple[int, ...]] = set()
    for binding in _combinations(over):
        steps = [evaluate(one, binding) for one in brackets]
        if any(step is None or step < 0 for step in steps):
            reach.decline("the index reads something no loop fixes")
            return set()
        found.add(tuple(step for step in steps if step is not None))
    return found


def _combinations(loops: list[LoopRange]) -> Iterator[dict[str, int]]:
    """Every binding of every enclosing loop's variable, innermost first."""
    if not loops:
        yield {}
        return
    head, rest = loops[0], loops[1:]
    for binding in head.bindings():
        for other in _combinations(rest):
            yield {**other, **binding}


def _record(
    found: Indirect, node: Node, container: str, path: tuple[int, ...], how: str
) -> None:
    """Add one resolved access as a write or a read."""
    parent = node.parent
    is_write = (
        parent is not None
        and parent.type in {"assignment_expression", "augmented_assignment_expression"}
    )
    if is_write and parent is not None:
        left = parent.child_by_field_name("left")
        if left is not None and left.start_byte == node.start_byte:
            found.writes.append(write_at(parent, container, path, how))
            return
    slot = (container, path)
    found.reads[slot] = found.reads.get(slot, 0) + 1
