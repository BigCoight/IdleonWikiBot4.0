"""The packed code a talent book grant carries, read from the call's argument.

``TalentBook1`` is the one item whose quantity argument is not a quantity. The
game packs the book into it: a digit saying how many digits the talent's
number takes, the number, then the level the book raises the talent's maximum
to. ``3649200`` is talent 649 to level 200, ``36481`` talent 648 to level 1.

**What the expression says is recorded, not what it means.** Three shapes say
something, and everything here reads the syntax tree:

- a literal number is the whole code: ``DropSomething("TalentBook1", 3649200)``;
- a concatenation keeps its literal head and the range its computed rest
  states: ``c.asNumber("3628" + 4 * c.randomInt(5, 25))`` is head ``3628``
  and 20 to 100;
- a value assigned earlier in the same expression, followed once: the whole
  code (``i = c.asNumber("3635100"), ... DropSomething("TalentBook1", i)``) or
  its level (``this._GenINFO[98] = c.randomInt(151, 204), ... "3621" +
  h.string(this._GenINFO[98])`` is head ``3621`` and 151 to 204).

A talent the game chooses when it runs (``"3" + h.string(list[i]) + "101"``)
keeps the head, which then holds only the talent number's width, and is marked
``chosen`` with the list it is read from (``RANDOlist[44]``); its level is still
read, ``101`` here. Anything else keeps the head
with no range, an admitted gap for its level. An argument with no literal head
records nothing.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

#: Single-argument calls that pass their argument through as the code: the
#: game turns the concatenated string back into a number, or a number into
#: the string it concatenates.
PASS_THROUGH = frozenset({"asNumber", "round", "floor", "string"})

#: How far up from the call an assignment of the rest's member is searched for.
#: The assignment sits in the same comma expression as the call, a few levels
#: out; further than this is another statement and another value.
ASSIGNMENT_DEPTH = 6


@dataclass(frozen=True)
class PackedCode:
    """What a packed argument says: its literal digits and the range of the rest."""

    #: The code's literal digits: the whole code where the argument is one
    #: number, the literal head where the rest is computed. Empty where the
    #: argument has no literal head.
    head: str = ""
    #: The literal digits that end the code after a talent chosen when the
    #: game runs: ``"3" + list[i] + "101"`` ends ``101``.
    tail: str = ""
    #: The range the computed level states, where it states one. ``None`` where
    #: the code is literal or the level is computed in a way nothing bounds.
    low: int | None = None
    high: int | None = None
    #: True where the talent itself is computed between the head and the level
    #: (``"3" + list[i] + ...``): the head holds only the talent number's width,
    #: and which talent it is comes from the route that reads the grant.
    chosen: bool = False
    #: The game's list a chosen talent is read from, as ``<list>[<index>]``
    #: (``RANDOlist[44]``), where the expression indexes one of the game's
    #: numbered lists by a literal. Empty otherwise.
    chosen_from: str = ""


def _text(node: Node) -> str:
    raw = node.text
    assert raw is not None
    return raw.decode("utf-8", errors="replace")


def _whole(node: Node) -> bool:
    return node.type == "number" and _text(node).isdigit()


def _callee(node: Node) -> str:
    """The name a call invokes: the property of a member call, or the identifier."""
    function = node.child_by_field_name("function")
    if function is None:
        return ""
    if function.type == "member_expression":
        prop = function.child_by_field_name("property")
        return _text(prop) if prop is not None else ""
    return _text(function) if function.type == "identifier" else ""


def _arguments(node: Node) -> list[Node]:
    holder = node.child_by_field_name("arguments")
    if holder is None:
        return []
    return [child for child in holder.named_children if child.type != "comment"]


def _unwrapped(node: Node) -> Node:
    """The node inside parentheses and the pass-through calls."""
    while True:
        if node.type == "parenthesized_expression" and node.named_children:
            node = node.named_children[0]
        elif (
            node.type == "call_expression"
            and _callee(node) in PASS_THROUGH
            and len(_arguments(node)) == 1
        ):
            node = _arguments(node)[0]
        else:
            return node


def _summands(node: Node) -> list[Node]:
    """The terms of a ``+`` chain, left to right; the node alone where it is none."""
    if node.type == "binary_expression":
        operator = node.child_by_field_name("operator")
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if (
            operator is not None
            and _text(operator) == "+"
            and left is not None
            and right is not None
        ):
            return _summands(_unwrapped(left)) + [_unwrapped(right)]
    return [node]


def _random(node: Node) -> tuple[int, int] | None:
    """``randomInt(a, b)`` with two whole literals, as its bounds."""
    if node.type != "call_expression" or _callee(node) != "randomInt":
        return None
    literals = [int(_text(one)) for one in _arguments(node) if _whole(one)]
    return (literals[0], literals[1]) if len(literals) == 2 else None


def _scaled(node: Node) -> tuple[int, int] | None:
    """``randomInt(a, b)``, or a whole literal times it, as the range it gives."""
    found = _random(node)
    if found is not None:
        return found
    if node.type != "binary_expression":
        return None
    operator = node.child_by_field_name("operator")
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if operator is None or _text(operator) != "*" or left is None or right is None:
        return None
    for factor, other in (
        (_unwrapped(left), _unwrapped(right)),
        (_unwrapped(right), _unwrapped(left)),
    ):
        bounds = _random(other)
        if _whole(factor) and bounds is not None:
            k = int(_text(factor))
            return k * bounds[0], k * bounds[1]
    return None


def _assignments(target: Node, call: Node) -> list[Node]:
    """The values every assignment of ``target`` before ``call`` gives it, in order.

    Searched in the comma expression the call sits in, the nearest one at most
    :data:`ASSIGNMENT_DEPTH` levels out: the game sets the level or the whole
    code a step or three before handing the book over, inside that expression
    (``a = x, cond && (a = y), GiveItem(..., a)``). Nothing outside it is read:
    a sibling branch of the same dispatch assigns the same scratch slot for
    another purchase.
    """
    wanted = _text(target)
    scope: Node | None = call.parent
    for _ in range(ASSIGNMENT_DEPTH):
        if scope is None or scope.type == "sequence_expression":
            break
        scope = scope.parent
    if scope is None or scope.type != "sequence_expression":
        return []
    found: list[tuple[int, Node]] = []
    stack = [scope]
    while stack:
        node = stack.pop()
        if node.start_byte >= call.start_byte:
            continue
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            if left is not None and right is not None and _text(left) == wanted:
                found.append((node.start_byte, right))
        stack.extend(node.children)
    return [value for _, value in sorted(found, key=lambda one: one[0])]


def _assignment(target: Node, call: Node) -> Node | None:
    """The value the last assignment of ``target`` before ``call`` gives it."""
    values = _assignments(target, call)
    return values[-1] if values else None


#: The nodes a value assigned before the call is looked up for: a variable, a
#: member, an index into one.
NAMED = ("identifier", "member_expression", "subscript_expression")


def _list_of(node: Node) -> str:
    """``RANDOlist[44]`` for ``lists.h.RANDOlist[44][i]``, or empty for anything else."""
    node = _unwrapped(node)
    if node.type != "subscript_expression":
        return ""
    inner = node.child_by_field_name("object")
    if inner is None or inner.type != "subscript_expression":
        return ""
    holder, index = (
        inner.child_by_field_name("object"),
        inner.child_by_field_name("index"),
    )
    if (
        holder is None
        or index is None
        or not _whole(index)
        or holder.type != "member_expression"
    ):
        return ""
    prop = holder.child_by_field_name("property")
    return f"{_text(prop)}[{_text(index)}]" if prop is not None else ""


def _level(node: Node, call: Node) -> tuple[str, int | None, int | None]:
    """A level part as its literal digits, or the range it states."""
    if node.type == "string" or _whole(node):
        return _text(node).strip("\"'"), None, None
    bounds = _scaled(node)
    if bounds is None and node.type in NAMED:
        # Every assignment is a level the book can have: a base roll, then a
        # chance at a higher one where an unlock allows it. The range is all of
        # them, or nothing where one is a value nothing bounds.
        ranges = [_scaled(_unwrapped(value)) for value in _assignments(node, call)]
        if ranges and all(one is not None for one in ranges):
            known = [one for one in ranges if one is not None]
            bounds = min(one[0] for one in known), max(one[1] for one in known)
    return ("", bounds[0], bounds[1]) if bounds else ("", None, None)


def packed_code(argument: Node, call: Node) -> PackedCode:
    """What a packed argument says, or an empty code where it has no literal head.

    Args:
        argument: The call's second argument.
        call: The grant call itself, the anchor an earlier assignment is found
            before.
    """
    node = _unwrapped(argument)
    if node.type in NAMED:
        value = _assignment(node, call)
        if value is None:
            return PackedCode()
        node = _unwrapped(value)
    if _whole(node):
        return PackedCode(head=_text(node))
    parts = _summands(node)
    literal = 0
    while literal < len(parts) and (
        parts[literal].type == "string" or _whole(parts[literal])
    ):
        literal += 1
    head = "".join(_text(part).strip("\"'") for part in parts[:literal])
    rest = parts[literal:]
    if not head or not rest:
        return PackedCode(head=head)
    if len(rest) > 2:
        return PackedCode(head=head, chosen=True)
    tail, low, high = _level(rest[-1], call)
    chosen = len(rest) == 2
    return PackedCode(
        head=head,
        tail=tail,
        low=low,
        high=high,
        chosen=chosen,
        chosen_from=_list_of(rest[0]) if chosen else "",
    )
