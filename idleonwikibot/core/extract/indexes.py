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

from collections.abc import Iterator
from dataclasses import dataclass, field

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.index_expressions import Shape, evaluate, shape_of, walk
from idleonwikibot.core.extract.local_containers import Locals
from idleonwikibot.core.extract.loop_ranges import LoopRange, loop_range
from idleonwikibot.core.extract.nodes import own_text
from idleonwikibot.core.extract.writes import (
    Slot,
    SlotWrite,
    attribute_of,
    function_name,
    write_at,
)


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
