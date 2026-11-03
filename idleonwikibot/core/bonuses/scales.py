"""The literal a term is multiplied by where a rule reads it.

Damage reads ``.4 * VaultUpgBonus(10)``: the upgrade adds 40% of its value, a
part of the effect neither the term nor its stacking says. A term read as an
operand of a product with a number has that number as its scale.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.bonuses.terms import Term, term_nodes
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse


def _operand(node: Node) -> Node:
    """The node a term's value is, past the parentheses and indexes around it."""
    while (parent := node.parent) is not None and (
            parent.type == "parenthesized_expression"
            or parent.type in ("subscript_expression", "member_expression")
            and parent.child_by_field_name("object") == node):
        node = parent
    return node


def _scale(node: Node, source: bytes) -> float:
    """The number ``node`` is multiplied by, 1 where it is not an operand of a product with one."""
    held = _operand(node)
    product = held.parent
    if product is None or product.type != "binary_expression":
        return 1.0
    operator = product.child_by_field_name("operator")
    if operator is None or text_of(operator, source) != "*":
        return 1.0
    other = product.child_by_field_name("left" if product.child_by_field_name("right") == held else "right")
    while other is not None and other.type == "parenthesized_expression" and other.named_children:
        other = other.named_children[0]
    return float(text_of(other, source)) if other is not None and other.type == "number" else 1.0


def term_scales(code: str) -> dict[Term, set[float]]:
    """Each term of one rule's code, with the numbers it is multiplied by, every place it is read."""
    source = code.encode()
    found: dict[Term, set[float]] = {}
    for term, node in term_nodes(parse(source).root_node, source):
        found.setdefault(term, set()).add(_scale(node, source))
    return found
