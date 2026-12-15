"""A rules fact's page-input term read as code: the numbers a call passes, the save slot a read names.

A fact declares each page input as the term the rule reads (``Holes("B_UPG",24,1)``,
``Holes[13][t]``); a repository that runs the term's own rule, or sets its slot, reads it here.
"""

from __future__ import annotations

from collections.abc import Mapping

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.locate import parse


def _term(term: str) -> Node:
    return nodes.unwrapped(parse(f"({term});".encode()).root_node.named_children[0].named_children[0])


def call_numbers(term: str) -> list[float]:
    """The numbers a game call passes after its key: ``Holes("B_UPG",24,1)`` is ``[24, 1]``."""
    return [float(nodes.own_text(one)) for one in nodes.call_arguments(_term(term))[1:]]


def call_index(term: str) -> int:
    """The one number a keyless game call passes: ``Companions(135)`` is 135.

    Raises:
        ValueError: If the call passes other than one whole number.
    """
    given = [nodes.own_text(one) for one in nodes.call_arguments(_term(term))]
    if len(given) != 1 or not given[0].isdigit():
        raise ValueError(f"{term} passes {given}, not one whole number")
    return int(given[0])


def slot_of(term: str, bound: Mapping[str, int]) -> tuple[str, tuple[int, ...]]:
    """A save slot a term names, each input in ``bound`` at its value: ``Holes[13][t]`` at ``t`` 24 is
    ``("Holes", (13, 24))``."""
    node, path = _term(term), list[int]()
    while node.type == "subscript_expression":
        index = nodes.unwrapped(node.child_by_field_name("index") or node)
        text = nodes.own_text(index)
        path.insert(0, bound[text] if text in bound else int(text))
        node = node.child_by_field_name("object") or node
    return nodes.own_text(node), tuple(path)
