"""Small shapes the code facts read, shared by the readers that meet them.

Each takes a node of the parsed bundle and answers one question about its
syntax: a field that must be there, an operator, the value inside the game's
``c.asNumber(...)`` wrapper, the parts of an ``&&`` chain. **A shape that is not
there raises** :class:`~core.extract.facts.FactNotFound` where a caller could
otherwise read on from the wrong node.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.facts import FactNotFound, walk
from idleonwikibot.core.extract.nodes import field as field


def chain_of(node: Node) -> Node:
    """The whole ``&&`` / ``||`` expression ``node`` is a part of."""
    current = node
    while current.parent is not None:
        parent = current.parent
        operator = parent.child_by_field_name("operator") if parent.type == "binary_expression" else None
        if parent.type == "parenthesized_expression" or (
            operator is not None and operator.type in ("&&", "||")
        ):
            current = parent
            continue
        break
    return unwrapped(current)


def conjuncts(node: Node, source: bytes) -> list[Node]:
    """``a && b && c`` as ``[a, b, c]``."""
    node = unwrapped(node)
    if node.type == "binary_expression" and operator_of(node, source) == "&&":
        return conjuncts(field(node, "left"), source) + conjuncts(field(node, "right"), source)
    return [node]


def loop_test(loop: Node) -> Node | None:
    """The test of a ``for`` statement, however the grammar wraps it."""
    test = loop.child_by_field_name("condition")
    if test is not None and test.type == "expression_statement":
        test = test.named_children[0] if test.named_children else None
    return unwrapped(test) if test is not None else None


def statement_of(node: Node) -> Node:
    """The nearest enclosing statement block, or the whole statement."""
    current = node
    while current.parent is not None and current.type not in ("statement_block", "expression_statement"):
        current = current.parent
    return current


def attribute_index(node: Node, source: bytes, attribute: str) -> int:
    """``n`` of the one ``getGameAttribute(attribute)[n]`` under ``node``."""
    found = set()
    for one in walk(node):
        if one.type == "subscript_expression" and text_of(field(one, "object"), source).endswith(
            f'getGameAttribute("{attribute}")'
        ):
            found.add(literal(field(one, "index"), source))
    if len(found) != 1:
        raise FactNotFound(f"`{text_of(node, source)[:80]}` reads {attribute} at {sorted(map(str, found))}")
    index = found.pop()
    if not isinstance(index, int):
        raise FactNotFound(f"{attribute}[{index!r}] is not an index")
    return index


def bare(node: Node) -> Node:
    """``node`` without parentheses or a ``c.asNumber(...)`` around it."""
    node = unwrapped(node)
    while node.type == "call_expression":
        function = node.child_by_field_name("function")
        arguments = node.child_by_field_name("arguments")
        if function is None or arguments is None or not function.text or not function.text.endswith(b".asNumber"):
            break
        if len(arguments.named_children) != 1:
            break
        node = unwrapped(arguments.named_children[0])
    return node


def operator_of(node: Node, source: bytes) -> str:
    operator = node.child_by_field_name("operator")
    return text_of(operator, source) if operator is not None else ""


def operands_of(node: Node, operator: str, source: bytes) -> tuple[Node, Node] | None:
    """``(left, right)`` of ``node`` where it is a binary ``operator``, both unwrapped."""
    node = unwrapped(node)
    if node.type != "binary_expression":
        return None
    said, left, right = (node.child_by_field_name(field) for field in ("operator", "left", "right"))
    if said is None or left is None or right is None or text_of(said, source) != operator:
        return None
    return unwrapped(left), unwrapped(right)
