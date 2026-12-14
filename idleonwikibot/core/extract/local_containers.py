"""Which save container a local variable holds at each point of a bundle."""

from __future__ import annotations

from bisect import bisect_right

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.index_expressions import walk
from idleonwikibot.core.extract.nodes import own_text
from idleonwikibot.core.extract.writes import attribute_of

#: Node types that introduce a function, and so a scope a local belongs to.
FUNCTIONS = frozenset(
    {
        "function_expression",
        "arrow_function",
        "function_declaration",
        "method_definition",
    }
)


class Locals:
    """Which container each local holds, at each point of the bundle.

    Built once and asked per use, because the alternative -- walking outwards
    from every subscript looking for a binding -- reads the same functions
    thousands of times over on a 25 MB file.

    **The nearest preceding binding wins.** The minifier reuses one temporary for
    several containers inside one function, so a name is not a container: it is a
    container between two offsets. Taking any binding of the name would attribute
    a write to whichever container happened to be bound first.
    """

    def __init__(self, tree: Tree) -> None:
        self._bound: dict[tuple[tuple[int, int], str], list[tuple[int, str]]] = {}
        self._root = (0, tree.root_node.end_byte)
        for node in walk(tree.root_node):
            if node.type == "variable_declarator":
                name = node.child_by_field_name("name")
                value = node.child_by_field_name("value")
            elif node.type == "assignment_expression":
                name = node.child_by_field_name("left")
                value = node.child_by_field_name("right")
            else:
                continue
            if name is None or value is None or name.type != "identifier":
                continue
            container = attribute_of(value)
            if container is None:
                continue
            key = (self._scopes(node)[0], own_text(name))
            self._bound.setdefault(key, []).append((node.start_byte, container))
        for held_by_name in self._bound.values():
            held_by_name.sort()

    def _scopes(self, node: Node) -> list[tuple[int, int]]:
        """The enclosing functions' extents, innermost first, then the file.

        Compared by extent rather than by identity for the reason
        :mod:`extract.writes` gives about assignment targets: tree-sitter hands
        out a fresh wrapper for the same node every time it is asked, so ``is``
        is never true and every scope would look distinct.
        """
        found: list[tuple[int, int]] = []
        current = node.parent
        while current is not None:
            if current.type in FUNCTIONS:
                found.append((current.start_byte, current.end_byte))
            current = current.parent
        found.append(self._root)
        return found

    def container_at(self, use: Node) -> str | None:
        """The container this identifier holds here, or ``None``."""
        name = own_text(use)
        for scope in self._scopes(use):
            held_by_name = self._bound.get((scope, name))
            if not held_by_name:
                continue
            offsets = [offset for offset, _ in held_by_name]
            at = bisect_right(offsets, use.start_byte) - 1
            # Bound only *after* this use: the value here came from somewhere
            # else, and guessing it is the later binding would attribute the use
            # to a container the code had not put in the name yet.
            return held_by_name[at][1] if at >= 0 else None
        return None
