"""Every function that reads one branch of a dispatch rule, and how it reads it.

A bonus the game computes in one place -- ``RandomEvent("KillroyBonuses", t)``
-- is used in many: a sailing multiplier, a farming chance, a sum of gallery
bonuses. Whether those uses apply what the bonus's screen prints is a question
about the **term the game writes around each call**: ``Math.max(1, v)``
multiplies by the bonus, ``1 + v / 100`` by a hundredth of it, and ``v`` inside
``(a + v + b) / 100`` adds it as a percentage.

:func:`readers` finds every call of the branch, names the function and branch
holding it, and records the term with the wrappers the game reads it through
(``Math.max`` and ``Math.min`` with a literal, ``/ 100``, ``1 +``) and whether
the term is added into a sum, divided by 100 or not. **It records, it does not
judge**: a repository runs the term against what the screen prints.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    literal,
    matches,
    place_of,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.code_shapes import field, operator_of
from idleonwikibot.core.extract.facts import FactNotFound


def calls_of(root: Node, block: str, key: str) -> list[Node]:
    """Every ``_customBlock_<block>("<key>", ...)`` call under ``root``."""
    return [
        one["call"]
        for one in matches(
            root,
            '((call_expression function: (member_expression property: (property_identifier) @f)'
            ' arguments: (arguments . (string (string_fragment) @key))) @call'
            f' (#eq? @f "_customBlock_{block}") (#eq? @key "{key}"))',
        )
    ]


def which(call: Node, source: bytes) -> int:
    """``t`` of ``Block("key", t, ...)``: the literal second argument."""
    arguments = field(call, "arguments").named_children
    value = literal(arguments[1], source) if len(arguments) > 1 else None
    if not isinstance(value, int):
        raise FactNotFound(f"`{text_of(call, source)[:80]}` asks for no literal index")
    return value


def readers(
    calls: list[Node], outside: Node, prototypes: dict[str, Node], source: bytes
) -> list[dict[str, Any]]:
    """Every call in ``calls`` not inside ``outside``, with the term around it.

    ``outside`` is the screen that prints the value, whose own calls are not
    uses of it. Two calls in one function that read the value the same way are
    one reader: ``NextCropChance`` reads a bonus once for the farm's total and
    once per plot.

    Returns:
        ``{"bonus", "place", "term", "sum"}`` per reader, ``bonus`` being the
        call's literal index.

    Raises:
        FactNotFound: If no call is outside ``outside``.
    """
    found: dict[tuple[int, str, str, str], None] = {}
    for call in calls:
        if outside.start_byte <= call.start_byte < outside.end_byte:
            continue
        term = _term(call, source)
        place = _place(prototypes, call, source)
        found[(which(call, source), place, text_of(term, source), _sum(term, source))] = None
    if not found:
        raise FactNotFound("no call is read outside the screen that prints it")
    return [
        {"bonus": bonus, "place": place, "term": term, "sum": summed}
        for bonus, place, term, summed in sorted(found)
    ]


def _term(call: Node, source: bytes) -> Node:
    """The call with the wrappers the game reads it through.

    ``Math.max(k, v)``, ``Math.min(k, v)``, ``v / 100`` and ``1 + v / 100``
    are kept, with any parentheses around them; a sum or a product is not.
    """
    node = call
    while node.parent is not None:
        parent = node.parent
        if parent.type == "parenthesized_expression":
            node = parent
            continue
        if parent.type == "arguments" and parent.parent is not None:
            caller = parent.parent
            arguments = parent.named_children
            if (
                text_of(field(caller, "function"), source) in ("Math.max", "Math.min")
                and len(arguments) == 2
                and arguments[1] == node
                and unwrapped(arguments[0]).type == "number"
            ):
                node = caller
                continue
        if parent.type == "binary_expression":
            right = unwrapped(field(parent, "right"))
            left = unwrapped(field(parent, "left"))
            if operator_of(parent, source) == "/" and field(parent, "left") == node and right.type == "number":
                node = parent
                continue
            if (
                operator_of(parent, source) == "+"
                and field(parent, "right") == node
                and left.type == "number"
                and literal(left, source) == 1
                and "/" in text_of(node, source)
            ):
                node = parent
                continue
        break
    return node


def _sum(term: Node, source: bytes) -> str:
    """``"none"``, ``"percent"`` where the sum is divided by 100, or ``"plain"``."""
    node, summed = term, False
    while node.parent is not None:
        parent = node.parent
        if parent.type == "parenthesized_expression":
            node = parent
            continue
        if parent.type == "binary_expression" and operator_of(parent, source) == "+":
            summed, node = True, parent
            continue
        break
    if not summed:
        return "none"
    above = node.parent
    if (
        above is not None
        and above.type == "binary_expression"
        and operator_of(above, source) == "/"
        and field(above, "left") == node
        and literal(field(above, "right"), source) == 100
    ):
        return "percent"
    return "plain"


def _place(prototypes: dict[str, Node], call: Node, source: bytes) -> str:
    """``Block.Key`` for a call inside a dispatch branch, else the method holding it."""
    block = place_of(prototypes, call, source).split("_customBlock_")[-1]
    current = call
    while current.parent is not None:
        parent = current.parent
        if parent.type == "if_statement" and parent.child_by_field_name("consequence") == current:
            key = _dispatch_key(field(parent, "condition"), source)
            if key is not None:
                return f"{block}.{key}"
        current = parent
    return block


def _dispatch_key(condition: Node, source: bytes) -> str | None:
    """``K`` of ``"K" == e``."""
    test = unwrapped(condition)
    if test.type == "binary_expression" and operator_of(test, source) == "==":
        key = unwrapped(field(test, "left"))
        if key.type == "string" and unwrapped(field(test, "right")).type == "identifier":
            value = literal(key, source)
            return value if isinstance(value, str) else None
    return None
