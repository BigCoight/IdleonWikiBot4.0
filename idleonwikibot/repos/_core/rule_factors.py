"""One factor of a rule that is a product: the one that reads a given term.

A stat's rule such as ``SproutValueNonPlantMulti`` is a long product of factors, each a bonus
read from one place. A row that stands for one of them needs that factor's own text, which
:func:`factor_reading` finds in the syntax tree, never in the text.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.run_rule import RuleRefused, term_name
from idleonwikibot.repos._core.overrides.saves import named_slot


def slot_term(name: str) -> str:
    """The term a rule reads the save slot named ``name`` as (``Gaming[8]``), by the save indexes' name."""
    container, path = named_slot(name)
    return container + "".join(f"[{one}]" for one in path)


def factors(node: Node) -> list[Node]:
    """The factors a ``*`` chain multiplies, each out of its parentheses."""
    node = nodes.unwrapped(node)
    if node.type == "binary_expression" and nodes.operator(node) == "*":
        return factors(nodes.field(node, "left")) + factors(nodes.field(node, "right"))
    return [node]


def factor_reading(expression: str, term: str) -> str:
    """The text of the factor of ``expression`` that reads ``term`` (a ``term_name``).

    Raises:
        RuleRefused: If no factor, or more than one, reads the term.
    """
    tree = parse(f"({expression});".encode())
    top = tree.root_node.named_children[0].named_children[0]
    found = [one for one in factors(top) if any(term_name(inner) == term for inner in nodes.every_node(one))]
    if len(found) != 1:
        raise RuleRefused(f"{len(found)} factors of the rule read {term}")
    return nodes.own_text(found[0])
