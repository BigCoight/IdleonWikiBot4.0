"""The expression a subscript is indexed by: what shape it is, and the whole number it folds to, if any."""

from __future__ import annotations

from collections.abc import Iterator
from enum import StrEnum

from tree_sitter import Node

from idleonwikibot.core.extract.nodes import own_text
from idleonwikibot.core.extract.save_keys import GAME_ATTRIBUTE

#: Calls whose value is their argument, as far as a slot number is concerned.
#: Haxe writes one of these round nearly every index, and refusing to look
#: through them would decline the majority of the loops this module exists for.
TRANSPARENT = frozenset({"floor", "round", "ceil", "asNumber", "asInt"})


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
