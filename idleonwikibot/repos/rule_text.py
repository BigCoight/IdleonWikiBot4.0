"""A stored game rule written as a formula a reader can follow.

A repository that publishes a rule's effect publishes its numbers, run from the
rule (:mod:`repos.code_rules`); a page that states the formula as well needs the
rule's text without the engine around it. This prints the expression the facts
pass stored with every term the caller names replaced by its symbol,
``c.asNumber(...)`` dropped, ``Math.max`` written ``max``, ``Math.pow(a, b)`` written ``a^b``, a product written
with ``·`` and a number as a person writes it (``.05`` is ``0.05``).

**A term nobody named is refused**, as :func:`core.logic.run_rule.run_rule`
refuses one nobody bound: a formula printed with ``a.engine.getGameAttribute``
left in it, or with a guessed symbol, would read as the game's.
"""

from __future__ import annotations

from collections.abc import Mapping

from tree_sitter import Node

from idleonwikibot.core.extract.evaluate import parse_number
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.run_rule import CONVERSIONS, RuleRefused, term_name

__all__ = ["readable"]

#: How each operator is written. ``*`` is a centred dot.
OPERATORS = {"*": "·", "/": "/", "+": "+", "-": "−", "%": "mod", "<": "<", ">": ">"}


def readable(expression: str, symbols: Mapping[str, str]) -> str:
    """``expression`` with each term in ``symbols`` written as its symbol.

    Args:
        symbols: ``term_name`` of a term (``OptionsListAccount[107]``,
            ``NONdummies[47]``, ``this._dummynumber``) to the symbol it is
            printed as.

    Raises:
        RuleRefused: If the expression reads a term ``symbols`` does not name,
            or holds a construct this does not print.
    """
    tree = parse(f"({expression});".encode())
    statement = tree.root_node.named_children[0]
    return _text(statement.named_children[0], symbols, top=True)


def _text(node: Node, symbols: Mapping[str, str], top: bool = False) -> str:
    named = term_name(node)
    if named is not None and named in symbols:
        return symbols[named]
    if node.type == "parenthesized_expression":
        inner = _text(node.named_children[0], symbols, top=top)
        return inner if top or _is_atom(node.named_children[0]) else f"({inner})"
    if node.type == "number":
        return _number(node)
    if node.type == "binary_expression":
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        operator = node.child_by_field_name("operator")
        if left is None or right is None or operator is None:
            raise RuleRefused(f"`{_raw(node)[:80]}` is not a whole binary expression")
        written = OPERATORS.get(_raw(operator))
        if written is None:
            raise RuleRefused(f"`{_raw(operator)}` is not printed")
        return f"{_text(left, symbols)} {written} {_text(right, symbols)}"
    if node.type == "call_expression":
        return _call(node, symbols)
    raise RuleRefused(f"`{_raw(node)[:80]}` is a term nobody named")


def _call(node: Node, symbols: Mapping[str, str]) -> str:
    callee, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
    if callee is None or arguments is None or callee.type != "member_expression":
        raise RuleRefused(f"`{_raw(node)[:80]}` calls no method")
    method = _raw(callee.child_by_field_name("property") or callee)
    receiver = _raw(callee.child_by_field_name("object") or callee)
    if method in CONVERSIONS and len(arguments.named_children) == 1:
        return _text(arguments.named_children[0], symbols)
    if receiver != "Math":
        raise RuleRefused(f"`{term_name(node) or _raw(node)[:80]}` is a term nobody named")
    if method == "pow" and len(arguments.named_children) == 2:
        base, power = (_operand(one, symbols) for one in arguments.named_children)
        return f"{base}^{power}"
    parts = [_text(one, symbols, top=True) for one in arguments.named_children]
    return f"{method}({', '.join(parts)})"


def _operand(node: Node, symbols: Mapping[str, str]) -> str:
    """``node`` written to stand beside ``^``: in parentheses unless it is one term."""
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    text = _text(node, symbols, top=True)
    named = term_name(node)
    return text if _is_atom(node) or (named is not None and named in symbols) else f"({text})"


def _is_atom(node: Node) -> bool:
    return node.type in ("number", "identifier", "call_expression", "subscript_expression", "member_expression")


def _number(node: Node) -> str:
    value = parse_number(_raw(node))
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return f"{value:g}" if abs(value) >= 1e-4 else repr(value)


def _raw(node: Node) -> str:
    return (node.text or b"").decode("utf-8", "replace")
