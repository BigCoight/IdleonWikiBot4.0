"""The conditions that guard a node: what must hold for the code to reach it.

Walking up from a node to the function holding it, each of these adds tests:

- an ``if`` whose consequence holds the node: its condition, each part of an
  ``&&`` chain on its own;
- an ``if`` whose alternative holds it: its condition, negated whole;
- an ``&&`` whose right side holds it: the left side's parts;
- an ``||`` whose right side holds it: the left side, negated whole;
- a conditional (``a ? b : c``): its condition for ``b``, negated for ``c``.

A test written as a comma sequence (``(x = 1, y > 2)``) is its last part, its value.

A test is its source text and whether it is negated. The innermost come first.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of, unwrapped

#: The nodes a walk stops at: a guard outside the function is not this code's.
BOUNDARIES = frozenset({"function_declaration", "function_expression", "arrow_function", "method_definition",
                        "function"})


@dataclass(frozen=True)
class Guard:
    """One test on the way to a node."""

    text: str
    negated: bool = False
    #: The test's node, for a reader that looks inside it.
    node: Node | None = None


def guards(node: Node, source: bytes) -> list[Guard]:
    """Every test the code passes to reach ``node``, innermost first."""
    out: list[Guard] = []
    child, parent = node, node.parent
    while parent is not None and parent.type not in BOUNDARIES:
        if parent.type == "if_statement":
            condition = parent.child_by_field_name("condition")
            if condition is not None:
                if parent.child_by_field_name("consequence") == child:
                    out += [Guard(text_of(one, source), node=one) for one in conjoined(valued(condition), source)]
                elif parent.child_by_field_name("alternative") == child:
                    out.append(Guard(text_of(valued(condition), source), True, valued(condition)))
        elif parent.type == "binary_expression" and parent.child_by_field_name("right") == child:
            left = parent.child_by_field_name("left")
            operator = parent.child_by_field_name("operator")
            said = text_of(operator, source) if operator is not None else ""
            if left is not None and said == "&&":
                out += [Guard(text_of(one, source), node=one) for one in conjoined(valued(left), source)]
            elif left is not None and said == "||":
                out.append(Guard(text_of(valued(left), source), True, valued(left)))
        elif parent.type == "ternary_expression":
            condition = parent.child_by_field_name("condition")
            if condition is not None:
                if parent.child_by_field_name("consequence") == child:
                    out += [Guard(text_of(one, source), node=one) for one in conjoined(valued(condition), source)]
                elif parent.child_by_field_name("alternative") == child:
                    out.append(Guard(text_of(valued(condition), source), True, valued(condition)))
        child, parent = parent, parent.parent
    return out


def valued(node: Node) -> Node:
    """The node a test's value comes from: inside parentheses, and the last part of a comma sequence."""
    node = unwrapped(node)
    while node.type == "sequence_expression" and node.named_children:
        node = unwrapped(node.named_children[-1])
    return node


def conjoined(node: Node, source: bytes) -> list[Node]:
    """The parts an ``&&`` chain joins, each unwrapped; the node itself where there is no ``&&``."""
    if node.type == "binary_expression":
        operator = node.child_by_field_name("operator")
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if operator is not None and text_of(operator, source) == "&&" and left is not None and right is not None:
            return conjoined(valued(left), source) + conjoined(unwrapped(right), source)
    return [node]


def disjoined(node: Node, source: bytes) -> list[Node]:
    """The parts an ``||`` chain joins, each unwrapped; the node itself where there is no ``||``."""
    if node.type == "binary_expression":
        operator = node.child_by_field_name("operator")
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if operator is not None and text_of(operator, source) == "||" and left is not None and right is not None:
            return disjoined(valued(left), source) + disjoined(unwrapped(right), source)
    return [node]


__all__ = ["Guard", "conjoined", "disjoined", "guards", "valued"]
