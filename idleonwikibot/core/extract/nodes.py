"""Reading a parse-tree node: its text, a named child, its operator, its arguments.

**The one place these live.** A hand reader or a logic pass that needs a node's
text or a named child imports from here (or from `code_literals`, which
re-exports them); it never writes its own. None of them records a read: a
reader that must record what it read goes through `code_literals.text_of`.
"""

from __future__ import annotations

from collections.abc import Iterator

from tree_sitter import Node

from idleonwikibot.core.extract.errors import FactNotFound


def text(node: Node, source: bytes) -> str:
    """The source text a node spans, undecodable bytes replaced."""
    return source[node.start_byte : node.end_byte].decode("utf-8", "replace")


def own_text(node: Node) -> str:
    """A node's own text, empty where the node carries none."""
    raw = node.text
    return raw.decode("utf-8", "replace") if raw is not None else ""


def field(node: Node, name: str) -> Node:
    """The named child, or a refusal saying which node lacks it."""
    child = node.child_by_field_name(name)
    if child is None:
        raise FactNotFound(f"a {node.type} with no {name}")
    return child


def operator(node: Node) -> str:
    """The type of a node's operator, empty where it has none."""
    found = node.child_by_field_name("operator")
    return found.type if found is not None else ""


def call_arguments(node: Node) -> list[Node]:
    """The argument expressions of a call or a ``new``, comments left out."""
    holder = node.child_by_field_name("arguments")
    if holder is None:
        return []
    return [child for child in holder.named_children if child.type != "comment"]


def unwrapped(node: Node) -> Node:
    """The node inside any parentheses around it."""
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[-1]
    return node



def read_into(node: Node) -> bool:
    """Whether ``node``, past the parentheses around it, is what a member or subscript reads into (``i`` of ``i.h``)."""
    holder = node.parent
    while holder is not None and holder.type == "parenthesized_expression":
        node, holder = holder, holder.parent
    return holder is not None and holder.type in {"subscript_expression", "member_expression"} and holder.child_by_field_name("object") == node


def walk(node: Node) -> Iterator[Node]:
    """The node, then every node under it, each parent before its children in order.

    Walked with a stack rather than by recursion, so a deep tree cannot reach the
    recursion limit.
    """
    stack = [node]
    while stack:
        one = stack.pop()
        yield one
        stack.extend(reversed(one.children))


def every_node(node: Node) -> Iterator[Node]:
    """The node and every node under it, for a search that needs each once and no order."""
    stack = [node]
    while stack:
        current = stack.pop()
        yield current
        stack.extend(current.children)


def conjoined(node: Node) -> list[Node]:
    """The tests an ``&&`` chain joins, each on its own and out of its parentheses."""
    node = unwrapped(node)
    if node.type == "binary_expression" and operator(node) == "&&":
        return conjoined(field(node, "left")) + conjoined(field(node, "right"))
    return [node]
