"""Reads several hand readers share, built on :mod:`code_literals`."""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    matches,
    raised_by,
    text_of,
)


def text_or_blank(node: Node | None, source: bytes) -> str:
    """The source text a node spans, empty where there is no node."""
    return text_of(node, source) if node is not None else ""


def raises(node: Node, source: bytes) -> dict[str, float]:
    """The account slots ``node`` raises by a literal, by slot."""
    found: dict[str, float] = {}
    for one in matches(node, "((assignment_expression) @set)"):
        left, right = one["set"].child_by_field_name("left"), one["set"].child_by_field_name("right")
        slot = account_slot(left, source) if left is not None else None
        added = raised_by(right, slot, source) if slot is not None and right is not None else None
        if slot is not None and added is not None:
            found[str(slot)] = found.get(str(slot), 0) + added
    return found
