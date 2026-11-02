"""The game's lists a rule's code reads by name: a game attribute's ``.h.HolesInfo`` reads ``HolesInfo``.

A stat formula's term calls a block of the game's code (``Holes("CosmoBonusQTY", 10, 0)``); the list
that block's branch reads is where the term's rows are, and the repositories declaring that list as
a section read them (`BonusTermRepo`).
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.bonuses.terms import game_attribute
from idleonwikibot.core.bonuses.vocabulary import DNSM_NAMES
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.nodes import walk


def code_lists(code: str) -> frozenset[str]:
    """Every list the code reads by name: a game attribute's ``.h.<name>``, the totals table (`DNSM_NAMES`)
    aside. A save is read by its indexes (``Holes[1][0]``), never by ``.h``."""
    source = code.encode()
    found: set[str] = set()
    for node in walk(parse(source).root_node):
        holder = game_attribute(node, source)
        if holder is None or holder in DNSM_NAMES:
            continue
        held = node.parent
        named = held.parent if held is not None and held.type == "member_expression" else None
        if held is None or named is None or named.type != "member_expression":
            continue
        inner, outer = held.child_by_field_name("property"), named.child_by_field_name("property")
        if inner is not None and outer is not None and text_of(inner, source) == "h":
            found.add(text_of(outer, source))
    return frozenset(found)


def code_indexes(code: str, inputs: list[str]) -> dict[str, tuple[int, ...]]:
    """Each list the code reads by name, with the inputs indexing it, outermost first, each by its place
    among ``inputs``: ``CosmoUpgrades[0|t][0|i]`` with inputs ``t, i`` is ``(0, 1)``. An index naming no
    input, or several, ends the key there; a list read with no input index is left out. Where a list is
    read several ways, the longest key.

    An input the code assigns is no longer the argument (the minifier reuses its name as a loop
    variable), and one read only inside another lookup (``GodsInfo[Divinity[t]]``) is a value found by
    the argument, not the argument: neither indexes the list."""
    source = code.encode()
    root = parse(source).root_node
    assigned = _assigned(root, source)
    inputs = [one if one not in assigned else "" for one in inputs]
    found: dict[str, tuple[int, ...]] = {}
    for node in walk(root):
        holder = game_attribute(node, source)
        if holder is None or holder in DNSM_NAMES or node.parent is None:
            continue
        named = node.parent.parent
        if named is None or named.type != "member_expression":
            continue
        inner, outer = node.parent.child_by_field_name("property"), named.child_by_field_name("property")
        if inner is None or outer is None or text_of(inner, source) != "h":
            continue
        key = _indexed_by(named, source, inputs)
        name = text_of(outer, source)
        if key and len(key) > len(found.get(name, ())):
            found[name] = key
    return found


def _indexed_by(held: Node, source: bytes, inputs: list[str]) -> tuple[int, ...]:
    """The inputs indexing ``held`` through its subscripts, outermost first, until one names no single input.
    A number index picks a part of the list (``Research[58]``) and is passed over."""
    key: list[int] = []
    at = held
    while (up := at.parent) is not None and up.type == "subscript_expression" and up.child_by_field_name("object") == at:
        at = up
        index = up.child_by_field_name("index")
        if index is None or index.type == "number":
            continue
        named = set(_direct_names(index, source)) & set(inputs) - {""}
        if len(named) != 1:
            break
        key.append(inputs.index(named.pop()))
    return tuple(key)


#: The nodes that set the name they hold: ``t = …``, ``t += …``, ``t++``, ``var t = …``.
_SETTERS = {"assignment_expression": "left", "augmented_assignment_expression": "left",
            "update_expression": "argument", "variable_declarator": "name"}


def _assigned(root: Node, source: bytes) -> set[str]:
    """Every plain name the code sets."""
    found: set[str] = set()
    for node in walk(root):
        field = _SETTERS.get(node.type)
        target = node.child_by_field_name(field) if field else None
        if target is not None and target.type == "identifier":
            found.add(text_of(target, source))
    return found


def _direct_names(node: Node, source: bytes) -> list[str]:
    """The names in ``node`` outside any lookup inside it."""
    if node.type == "identifier":
        return [text_of(node, source)]
    if node.type == "subscript_expression":
        return []
    return [name for one in node.named_children for name in _direct_names(one, source)]
