"""Every place the game writes a numbered slot of the player's save state.

``save.OptionsListAccount[369]`` is a number nothing in the shipped data explains.
The reads cannot say what it holds -- they only take the value and use it -- so the
only code that knows is the code that *puts something there*. This module finds
those places.

It is a parser extension rather than a search. A regular expression over minified
JavaScript comes back with ``'3)'`` and ``'0)}}else this._GeneralINFO[88]=0'`` --
fragments cut through the middle of expressions, which is the failure mode this
project's coding style bans outright. Here the assignment is an AST node, its
right-hand side is an AST node, and both keep their extent.

Only literal indexes are collected. ``getGameAttribute("MonsterHP")[0|this._MonsterID]``
writes a slot chosen at run time, which names nothing: 266 of the 273 writes to
``MonsterAlive`` are of that shape, and a slot number that only exists while the
game runs is not a slot anybody can name.

What comes back is evidence, not an answer. ``OptionsList[5] = FamilyValuesMap
.MinigameHiscores[3]`` says the slot is holding a minigame hiscore; ``OptionsList[1]
= OptionsList[1] + 1`` says only that something is being counted. Deciding which
of those is worth a name is :mod:`core.tools.saves.save_slots`'s job, and confirming it is a
person's.
"""

from __future__ import annotations

import bisect
from dataclasses import dataclass

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.save_keys import GAME_ATTRIBUTE

#: How much of a right-hand side is worth keeping. Long enough for the whole of
#: almost every write, short enough that one 400-character expression cannot
#: fill a report page on its own.
VALUE_LIMIT = 160

#: Enclosing function names that say nothing about what is being written. Every
#: scene has an `init`, so it groups a thousand unrelated writes under one label.
GENERIC_FUNCTIONS = frozenset({"init", "<anonymous>"})

#: Nodes whose whole content is a value written into the source, with nothing
#: read to produce it. A slot only ever assigned these cannot be named from what
#: is written, because nothing that is written has a name.
CONSTANT_NODES = frozenset({"number", "string", "true", "false", "null", "undefined"})


#: A container and the literal path into it: ``("Holes", (11, 37))``. Spelled
#: once here because four modules key dictionaries on it and a respelling that
#: drifts is a lookup that silently finds nothing.
type Slot = tuple[str, tuple[int, ...]]


@dataclass(frozen=True, slots=True)
class SlotWrite:
    """One ``getGameAttribute("C")[7] = <something>`` in the bundle."""

    #: The game attribute written into, e.g. ``OptionsListAccount``.
    container: str
    #: The literal slot numbers, outermost first: ``(11, 37)`` for
    #: ``getGameAttribute("Holes")[11][37]``. A path rather than one number
    #: because the game's save is not flat -- 789 of the bundle's writes are two
    #: deep and one is three, and a finder that stopped at the first subscript
    #: could not see any of them.
    path: tuple[int, ...]
    #: The right-hand side as the game spells it, truncated to :data:`VALUE_LIMIT`.
    value: str
    #: The right-hand side's node type, which is what separates a constant from
    #: an expression without having to read the text back.
    value_kind: str
    #: The name of the function the write sits in. The minifier leaves these
    #: alone, so `_customEvent_OwlStuffz` is the developer's own word for it.
    function: str
    #: The named things the value was read out of, innermost last:
    #: ``("FamilyValuesMap", "MinigameHiscores")`` for a write of
    #: ``getGameAttribute("FamilyValuesMap").h.MinigameHiscores[3]``. Taken off
    #: the tree rather than out of :attr:`value`, so that finding a name in a
    #: write never comes down to a pattern matched against JavaScript text.
    sources: tuple[str, ...]
    #: Byte offset in the bundle, so a proposal can be checked by hand.
    offset: int
    #: How the slot number was arrived at, where it was not written down.
    #: Empty for a literal index, which is the overwhelming majority; otherwise
    #: the loop or the binding that fixed it, in the game's own terms. A slot
    #: number a pass worked out is a derived claim and says so, because in a
    #: report it is otherwise indistinguishable from one the source spells.
    reached: str = ""

    @property
    def is_constant(self) -> bool:
        """True when nothing was read to produce the value.

        A negated literal is still a literal: the minifier writes ``-1`` as a
        unary expression over ``1``.
        """
        return self.value_kind in CONSTANT_NODES or (
            self.value_kind == "unary_expression" and self.value.lstrip("-+!").isdigit()
        )

    @property
    def has_named_function(self) -> bool:
        """True when the enclosing function's name distinguishes this write."""
        return self.function not in GENERIC_FUNCTIONS


def text_of(node: Node) -> str:
    """A node's source text, with anything undecodable replaced rather than raised."""
    raw = node.text
    return raw.decode("utf-8", errors="replace") if raw is not None else ""


def attribute_of(node: Node) -> str | None:
    """The attribute name, when ``node`` is a ``getGameAttribute("X")`` call.

    ``None`` for anything else, including a call with a computed argument: the
    attribute has to be spelled in the source or there is no name to have.
    """
    if node.type != "call_expression":
        return None
    function = node.child_by_field_name("function")
    if function is None:
        return None
    name = function
    if function.type == "member_expression":
        prop = function.child_by_field_name("property")
        if prop is None:
            return None
        name = prop
    if text_of(name) != GAME_ATTRIBUTE:
        return None
    arguments = node.child_by_field_name("arguments")
    if arguments is None:
        return None
    given = [child for child in arguments.named_children if child.type != "comment"]
    if len(given) != 1 or given[0].type != "string":
        return None
    return text_of(given[0]).strip("\"'")


def _named_sources(value: Node) -> tuple[str, ...]:
    """Every named thing ``value`` reads, in the order the game writes them.

    ``getGameAttribute("FamilyValuesMap").h.MinigameHiscores[3]`` gives
    ``("FamilyValuesMap", "MinigameHiscores")``. Both halves matter: the
    container says which system, and the member says which part of it, and it is
    the member that usually carries the meaning.

    Minified members are dropped -- a name the compiler invented is not a name
    -- as are Haxe's ``.h`` and ``.length``, which are the language
    showing through rather than anything the game chose.
    """
    found: list[str] = []
    stack: list[Node] = [value]
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        attribute = attribute_of(node)
        if attribute is None:
            continue
        found.append(attribute)
        found.extend(_reached_from(node))
    ordered = sorted(set(found), key=found.index)
    return tuple(ordered)


def _reached_from(call: Node) -> list[str]:
    """The named members applied to a ``getGameAttribute`` call.

    Climbing out of the call is what separates ``MinigameHiscores`` -- a name the
    developer chose for part of a container -- from ``engine``, ``asNumber`` and
    the rest of the wrapping, which a plain walk over the value collects in equal
    number and which name nothing.
    """
    steps: list[str] = []
    node = call
    while True:
        parent = node.parent
        if parent is None or parent.type != "member_expression":
            return steps
        object_node = parent.child_by_field_name("object")
        if object_node is None or object_node.start_byte != node.start_byte:
            return steps
        prop = parent.child_by_field_name("property")
        if prop is not None:
            name = text_of(prop)
            if len(name) > 2 and name.isidentifier() and name != "length":
                steps.append(name)
        node = parent


def _function_name(node: Node) -> str:
    """The name of the nearest enclosing function.

    Climbs to the function and then to whatever names it. The bundle's own
    functions survive minification -- ``v._customBlock_OnPlayStart2`` is the
    developer's name -- but the object they hang off is a renamed temporary, so
    only the property is kept.
    """
    current = node.parent
    while current is not None:
        if current.type in {
            "function_expression",
            "arrow_function",
            "function_declaration",
            "method_definition",
        }:
            return _name_given_to(current)
        current = current.parent
    return "<top level>"


def _name_given_to(function: Node) -> str:
    parent = function.parent
    if parent is not None and parent.type == "assignment_expression":
        left = parent.child_by_field_name("left")
        if left is not None:
            if left.type == "member_expression":
                prop = left.child_by_field_name("property")
                if prop is not None:
                    return text_of(prop)
            return text_of(left)
    if parent is not None and parent.type in {"variable_declarator", "pair"}:
        key = parent.child_by_field_name("name") or parent.child_by_field_name("key")
        if key is not None:
            return text_of(key)
    named = function.child_by_field_name("name")
    return text_of(named) if named is not None else "<anonymous>"


def slot_path(node: Node) -> tuple[str, tuple[int, ...]] | None:
    """``(container, path)`` for a chain of literal subscripts on a save read.

    Walks ``getGameAttribute("Holes")[11][37]`` down to its base, collecting the
    numbers on the way. Returns None the moment an index is not a literal, which
    is the same refusal the single-index version made: a variable subscript names
    no particular slot, and deciding which one it walks over is a different piece
    of analysis than this.
    """
    path: list[int] = []
    current: Node | None = node
    while current is not None and current.type == "subscript_expression":
        index = current.child_by_field_name("index")
        if index is None or index.type != "number":
            return None
        path.append(int(text_of(index)))
        current = current.child_by_field_name("object")
    if current is None:
        return None
    container = attribute_of(current)
    if container is None:
        return None
    return container, tuple(reversed(path))


def slot_text(container: str, path: tuple[int, ...]) -> str:
    """``Holes[11][37]``, the way the deciphered logic writes it."""
    return container + "".join(f"[{index}]" for index in path)


def find_slot_writes(tree: Tree) -> list[SlotWrite]:
    """Every write to a numbered save slot, in bundle order.

    Walks with an explicit stack rather than recursing, for the same reason
    :func:`extract.locate.find_definitions` does: the bundle nests deeply enough
    to blow Python's recursion limit.
    """
    found: list[SlotWrite] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        if node.type != "assignment_expression":
            continue
        target = node.child_by_field_name("left")
        value = node.child_by_field_name("right")
        if target is None or value is None or target.type != "subscript_expression":
            continue
        reached = slot_path(target)
        if reached is None:
            continue
        container, path = reached
        found.append(write_at(node, container, path))
    found.sort(key=lambda write: write.offset)
    return found


def write_at(
    assignment: Node, container: str, path: tuple[int, ...], reached: str = ""
) -> SlotWrite:
    """One write, for an assignment already known to target this slot.

    Separate from :func:`find_slot_writes` because a second finder reaches slots
    this one refuses -- a loop's variable resolved to the numbers it takes -- and
    what a write *is* must not depend on which finder found it. A caller that
    built its own :class:`SlotWrite` would sooner or later fill one field
    differently, and the naming routes would then read two kinds of write.

    Args:
        assignment: The ``assignment_expression`` node.
        container: The attribute being written into.
        path: The slot numbers, outermost first.
        reached: How the slot number was worked out, where the source does not
            spell it. Empty for a literal index.
    """
    value = assignment.child_by_field_name("right")
    if value is None:  # pragma: no cover -- callers check before asking
        raise ValueError("An assignment with no right-hand side is not a write.")
    return SlotWrite(
        container=container,
        path=path,
        value=text_of(value)[:VALUE_LIMIT],
        value_kind=value.type,
        function=_function_name(assignment),
        sources=_named_sources(value),
        offset=assignment.start_byte,
        reached=reached,
    )


def find_slot_reads(tree: Tree) -> dict[tuple[str, tuple[int, ...]], int]:
    """How often each numbered slot is read, keyed by container and path.

    The counterpart to :func:`find_slot_writes`, and the reason the ceiling can
    be stated honestly: a slot that is read but never written cannot be named by
    this method at all, and saying how many of those there are is the difference
    between a limit and a silence.

    A read is counted where it *ends*, not at every level it passes through:
    ``Holes[11][37]`` is one read of ``Holes[11][37]``, not also a read of
    ``Holes[11]``. Counting the prefixes as well would say a row was read every
    time any one of its slots was, which is true of the array and useless about
    the slot. A read of the whole row -- ``len(save.Holes[11])`` -- still counts
    at its own depth, because that is where that read ends.
    """
    reads: dict[tuple[str, tuple[int, ...]], int] = {}
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        if node.type != "subscript_expression" or _is_assignment_target(node):
            continue
        if _is_inner_subscript(node):
            continue
        reached = slot_path(node)
        if reached is None:
            continue
        reads[reached] = reads.get(reached, 0) + 1
    return reads


def _is_inner_subscript(node: Node) -> bool:
    """True when this subscript is only the object of the one outside it.

    Compared by extent for the same reason :func:`_is_assignment_target` is:
    tree-sitter hands out a fresh wrapper for the same node each time it is
    asked for, so ``is`` is never true.
    """
    parent = node.parent
    if parent is None or parent.type != "subscript_expression":
        return False
    obj = parent.child_by_field_name("object")
    return (
        obj is not None
        and obj.start_byte == node.start_byte
        and obj.end_byte == node.end_byte
    )


def _is_assignment_target(node: Node) -> bool:
    """True when this access is the left-hand side of an assignment.

    Compared by extent rather than by identity: tree-sitter hands out a fresh
    wrapper for the same node each time it is asked for, so ``is`` is never true
    and the check would silently pass every write off as a read.
    """
    parent = node.parent
    if parent is None or parent.type not in {
        "assignment_expression",
        "augmented_assignment_expression",
    }:
        return False
    left = parent.child_by_field_name("left")
    return (
        left is not None
        and left.start_byte == node.start_byte
        and left.end_byte == node.end_byte
    )


def writes_by_slot(
    writes: list[SlotWrite],
) -> dict[tuple[str, tuple[int, ...]], list[SlotWrite]]:
    """Group writes by the slot they target, keeping bundle order within a slot."""
    grouped: dict[tuple[str, tuple[int, ...]], list[SlotWrite]] = {}
    for write in writes:
        grouped.setdefault((write.container, write.path), []).append(write)
    return grouped


def written_together(
    writes: list[SlotWrite], window: int
) -> dict[tuple[str, tuple[int, ...]], set[tuple[str, tuple[int, ...]]]]:
    """Which slots are written near each other in the same function.

    The brief's fourth kind of evidence: slots set side by side are usually one
    feature, so a named neighbour lends its subject to an unnamed slot. Proximity
    is measured in bytes rather than by counting statements, because the bundle
    has no statements to count -- it is one line.
    """
    offsets = sorted((write.offset, write) for write in writes)
    positions = [offset for offset, _ in offsets]
    neighbours: dict[
        tuple[str, tuple[int, ...]], set[tuple[str, tuple[int, ...]]]
    ] = {}
    for offset, write in offsets:
        first = bisect.bisect_left(positions, offset - window)
        last = bisect.bisect_right(positions, offset + window)
        key = (write.container, write.path)
        near = neighbours.setdefault(key, set())
        for _, other in offsets[first:last]:
            if other.function != write.function:
                continue
            other_key = (other.container, other.path)
            if other_key != key:
                near.add(other_key)
    return neighbours
