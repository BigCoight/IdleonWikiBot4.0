"""A roll's state tests and settings on an account slot, as fields rather than text.

A box's outcome often depends on the player's account: how many of the box
have been opened (``400<=c.asNumber(OptionsListAccount[25])``), whether a
milestone is spent. :mod:`core.extract.rolls` keeps every such test as the
code's text, which a page cannot read without parsing JavaScript. This reads
the one shape a page needs -- **a number literal compared with an account
slot**, either way round, with or without ``c.asNumber(...)`` -- into
``{"slot", "comparison", "value"}``, the comparison written with the slot on the
left and a failed test negated: ``!(400<=slot)`` is ``slot < 400``.

A test of any other shape -- a map, a scene name, a second slot, a computed
value -- is not read, and stays text only. Nothing here guesses.

A **setting** is an assignment of a literal to an account slot on a path:
``OptionsListAccount[25]=1001``, which ends the band the path was tested in.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    literal,
    text_of,
    unwrapped,
)

#: A comparison written the other way round: ``400 <= slot`` is ``slot >= 400``.
FLIPPED = {"<": ">", "<=": ">=", ">": "<", ">=": "<=", "==": "==", "!=": "!="}

#: A comparison that failed: ``!(slot >= 400)`` is ``slot < 400``.
NEGATED = {"<": ">=", "<=": ">", ">": "<=", ">=": "<", "==": "!=", "!=": "=="}


def account_test(node: Node, source: bytes, holds: bool) -> dict[str, Any] | None:
    """``{"slot", "comparison", "value"}`` for a literal compared with an account slot.

    Args:
        node: The condition, unwrapped.
        source: The bundle.
        holds: Whether the path took the condition as true.

    Returns:
        The test with the slot on the left, negated where it failed; None for a
        condition of any other shape.
    """
    node = unwrapped(node)
    if node.type != "binary_expression":
        return None
    operator_node = node.child_by_field_name("operator")
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if operator_node is None or left is None or right is None:
        return None
    operator = text_of(operator_node, source)
    if operator not in FLIPPED:
        return None
    slot, value = _slot_read(right, source), _number(left, source)
    if slot is not None and value is not None:
        operator = FLIPPED[operator]
    else:
        slot, value = _slot_read(left, source), _number(right, source)
        if slot is None or value is None:
            return None
    return {
        "slot": slot,
        "comparison": operator if holds else NEGATED[operator],
        "value": value,
    }


def account_setting(target: Node, value: Node, source: bytes) -> dict[str, Any] | None:
    """``{"slot", "value"}`` for an account slot assigned a number literal; else None."""
    slot = account_slot(target, source)
    number = _number(value, source)
    if slot is None or number is None:
        return None
    return {"slot": slot, "value": number}


def _slot_read(node: Node, source: bytes) -> int | None:
    """The slot ``node`` reads, bare or through a one-argument call (``c.asNumber``)."""
    node = unwrapped(node)
    if node.type == "call_expression":
        arguments = node.child_by_field_name("arguments")
        if arguments is None or len(arguments.named_children) != 1:
            return None
        node = arguments.named_children[0]
    return account_slot(node, source)


def _number(node: Node, source: bytes) -> float | int | None:
    """A number literal's value, negative ones included; None for anything else."""
    node = unwrapped(node)
    if node.type == "number":
        value = literal(node, source)
        return value if isinstance(value, (int, float)) else None
    if node.type == "unary_expression" and text_of(node, source).startswith("-"):
        inner = unwrapped(node.named_children[-1]) if node.named_children else None
        if inner is not None and inner.type == "number":
            value = literal(inner, source)
            return -value if isinstance(value, (int, float)) else None
    return None
