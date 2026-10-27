"""Where a match sits in a dispatch block: the rule key it is under, and the
values of the block's other parameters that send the code elsewhere.

A block dispatches on its first parameter (``if ("Max" == e)``, ``0 == e ? ...``);
a conditional on another parameter on the way (``2 == t ? a : node``) means
the match is not reached for that value.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of


def _first_parameter(node: Node, source: bytes) -> str | None:
    """The name of the first parameter of the function holding ``node``: a rule's key."""
    at = node.parent
    while at is not None and at.type not in ("function_expression", "function_declaration", "arrow_function"):
        at = at.parent
    params = at.child_by_field_name("parameters") if at is not None else None
    first = params.named_children[0] if params is not None and params.named_children else None
    return text_of(first, source) if first is not None and first.type == "identifier" else None


def dispatch_key(node: Node, source: bytes) -> tuple[str | None, list[int]]:
    """The rule key ``node`` is under (``if ("Max" == e)``, ``0 == e ? ...``: a test of
    the block's first parameter), and the values of its other parameters a
    conditional or ``if`` on the way sends elsewhere (``2 == t ? a : node``)."""
    key: str | None = None
    unless: list[int] = []
    rule = _first_parameter(node, source)
    child, at = node, node.parent
    while at is not None and key is None:
        if at.type in ("ternary_expression", "if_statement"):
            test = at.child_by_field_name("condition")
            while test is not None and test.type == "parenthesized_expression" and test.named_children:
                test = test.named_children[0]
            operator = test.child_by_field_name("operator") if test is not None else None
            if test is not None and operator is not None and text_of(operator, source) == "==":
                sides = [one for one in (test.child_by_field_name("left"), test.child_by_field_name("right")) if one]
                named = next((text_of(one, source) for one in sides if one.type == "identifier"), None)
                value = next((text_of(one, source) for one in sides if one.type in ("string", "number")), None)
                inside = at.child_by_field_name("consequence")
                held = inside is not None and inside.start_byte <= child.start_byte and child.end_byte <= inside.end_byte
                if named is not None and value is not None:
                    if named == rule and held:
                        key = value.strip("\"'")
                    elif named != rule and not held and value[:1].isdigit():
                        unless.append(int(float(value)))
        child, at = at, at.parent
    return key, sorted(unless)
