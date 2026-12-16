"""The branches of a rule that the literal arguments it is read with rule out.

``Sailing("SlabboBonus", 6, 0)`` runs only the ``6 == t`` link of the Slab's chain, so a
stat that reads it reads that link's terms and none of the others'. A condition is
decided only where it compares an input bound to a number with a number (``==``,
``!=``), or joins such comparisons with ``&&`` or ``||``; any other condition keeps
both of its branches.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.nodes import unwrapped, walk

#: A rule's inputs bound to the literal numbers a read passes them, in the rule's order.
Bound = tuple[tuple[str, float], ...]

#: The nodes that choose between two branches by a condition.
CHOOSERS = ("ternary_expression", "if_statement")


def bindings(inputs: Sequence[str], arguments: Sequence[object]) -> Bound:
    """Each input given a literal number, paired with it in order; a computed argument binds nothing."""
    return tuple((name, float(value)) for name, value in zip(inputs, arguments, strict=False)
                 if isinstance(value, int | float) and not isinstance(value, bool))


def call_bindings(block: str, arguments: Sequence[object], rule: str, inputs: Sequence[str]) -> Bound:
    """The inputs of ``rule`` a call of ``block`` binds: a keyed rule's first argument is its key
    (``Sailing("SlabboBonus", 6, 0)`` binds ``t`` to 6 and ``i`` to 0); a whole block's are all inputs."""
    return bindings(inputs, arguments if rule == f"{block}.{block}" else arguments[1:])


def _number(node: Node, source: bytes) -> float | None:
    if node.type != "number":
        return None
    try:
        return float(text_of(node, source))
    except ValueError:
        return None


def _joined(operator: str, left: bool | None, right: bool | None) -> bool | None:
    """``&&`` or ``||`` of two decisions, each true, false or undecided."""
    if operator == "&&":
        return False if False in (left, right) else True if left and right else None
    return True if True in (left, right) else False if left is False and right is False else None


def decided(condition: Node | None, source: bytes, bound: Mapping[str, float]) -> bool | None:
    """Whether the bound inputs make the condition true or false; None where they do not settle it."""
    if condition is None:
        return None
    node = unwrapped(condition)
    operator, left, right = (node.child_by_field_name(one) for one in ("operator", "left", "right"))
    if node.type != "binary_expression" or operator is None or left is None or right is None:
        return None
    said = text_of(operator, source)
    if said in ("&&", "||"):
        return _joined(said, decided(left, source, bound), decided(right, source, bound))
    if said not in ("==", "===", "!=", "!=="):
        return None
    for number, other in ((left, right), (right, left)):
        value, name = _number(number, source), text_of(unwrapped(other), source)
        if value is not None and name in bound:
            return (value == bound[name]) == (said in ("==", "==="))
    return None


def untaken(root: Node, source: bytes, bound: Bound) -> list[tuple[int, int]]:
    """The byte spans of the branches the bound inputs rule out, none where nothing is bound."""
    if not bound:
        return []
    held = dict(bound)
    spans: list[tuple[int, int]] = []
    for node in walk(root):
        if node.type not in CHOOSERS:
            continue
        chosen = decided(node.child_by_field_name("condition"), source, held)
        skipped = None if chosen is None else node.child_by_field_name("alternative" if chosen else "consequence")
        if skipped is not None:
            spans.append((skipped.start_byte, skipped.end_byte))
    return spans


def is_untaken(node: Node, spans: Sequence[tuple[int, int]]) -> bool:
    """Whether the node sits in a branch the bound inputs rule out."""
    return any(start <= node.start_byte < end for start, end in spans)
