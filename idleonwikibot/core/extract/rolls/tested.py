"""Which statements of a body a roll's selector tests."""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped


def tested_statements(body: Node, source: bytes, subject: str, value: str) -> list[Node]:
    """The statements of ``body`` whose test selects ``subject == value``.

    Each is the ``if`` or conditional whose condition holds the test -- on
    either side of an ``&&`` or ``||``, or as the last element of a condition
    the minifier folded statements into -- or the ``&&`` chain the test is
    part of. A statement nested in one already listed is not listed twice, and
    the statements come in the order the code holds them, so a later override
    of an outcome runs after the roll it overrides.
    """
    tests: list[Node] = []
    stack = [body]
    while stack:
        node = stack.pop()
        if node.type == "binary_expression":
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            operator = node.child_by_field_name("operator")
            if (
                operator is not None
                and text_of(operator, source) == "=="
                and left is not None
                and unwrapped(left).type == "string"
                and right is not None
                and text_of(right, source) == subject
                and literal(left, source) == value
            ):
                tests.append(node)
        stack.extend(node.named_children)
    found: list[Node] = []
    for test in sorted(tests, key=lambda one: one.start_byte):
        node = test
        while node.parent is not None and (
            node.parent.type == "parenthesized_expression"
            or _is_logical(node.parent, source)
            or (
                node.parent.type == "sequence_expression"
                and node.parent.named_children[-1] == node
            )
        ):
            node = node.parent
        owner = node.parent
        if owner is not None and owner.type in ("if_statement", "ternary_expression"):
            condition = owner.child_by_field_name("condition")
            if condition is not None and condition.start_byte == node.start_byte:
                node = owner
        if any(one.start_byte <= node.start_byte and node.end_byte <= one.end_byte for one in found):
            continue
        found = [
            one
            for one in found
            if not (node.start_byte <= one.start_byte and one.end_byte <= node.end_byte)
        ]
        found.append(node)
    return sorted(found, key=lambda one: one.start_byte)


def _is_logical(node: Node, source: bytes) -> bool:
    """Whether ``node`` is an ``&&`` or ``||``."""
    operator = node.child_by_field_name("operator")
    return (
        node.type == "binary_expression"
        and operator is not None
        and text_of(operator, source) in ("&&", "||")
    )
