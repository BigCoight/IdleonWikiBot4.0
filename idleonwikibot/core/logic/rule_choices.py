"""The calls a rule makes to name its choice, each answering with the name it passes.

A rule whose arms pick one of the game's named things (``this.actor.setAnimation("green")``) gives
that name once each call is bound to the text it passes.
"""

from __future__ import annotations

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.evaluate_values import unescape
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.logic.run_rule import parsed_expression
from idleonwikibot.core.logic.term_names import term_name


def named_calls(expression: str, method: str) -> dict[str, Evaluated]:
    """Each call of ``method`` with one text argument in ``expression``, by its term name, bound to that text."""
    _tree, root = parsed_expression(expression)
    found: dict[str, Evaluated] = {}
    for node in nodes.walk(root):
        callee = node.child_by_field_name("function") if node.type == "call_expression" else None
        arguments = node.child_by_field_name("arguments")
        if callee is None or arguments is None or callee.type != "member_expression":
            continue
        named = callee.child_by_field_name("property")
        given = arguments.named_children
        if named is None or nodes.own_text(named) != method or len(given) != 1 or given[0].type != "string":
            continue
        term = term_name(node)
        if term is not None:
            found[term] = unescape(nodes.own_text(given[0])[1:-1])
    return found
