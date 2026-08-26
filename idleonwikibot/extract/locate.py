"""Find the game's data functions in the bundle.

3.0 located sections by regular expression: a hand-registered start string such as
``"JadeUpg = function ()"`` and a heuristic end pattern (``\\};`` or ``\\}\\)[,;]``,
switched on whether the build was the Steam one). That registry of ~180 entries had
to be edited by hand, silently produced an empty string when a name changed, and
needed the bundle run through prettier first so the patterns would match.

Here we parse the bundle once with tree-sitter and walk the tree for assignments of
the shape ``<anything>.Name = function () { ... }``. Formatting is irrelevant, brace
matching is the parser's problem, and the result is a complete inventory rather than
only the sections someone remembered to register -- which is what makes the
version-to-version "what appeared this patch" report possible.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import tree_sitter_javascript
from tree_sitter import Language, Node, Parser, Tree

JAVASCRIPT = Language(tree_sitter_javascript.language())


@dataclass(frozen=True)
class Definition:
    """One ``owner.name = function (...) { body }`` found in the bundle."""

    name: str
    owner: str
    body: Node
    parameters: tuple[str, ...]
    offset: int

    @property
    def is_data_function(self) -> bool:
        """True when this takes no arguments, and so can be evaluated as data.

        Every section 3.0 read is a zero-argument function. Ones taking arguments
        are engine logic (the ``_customBlock_*`` family), which the extractor
        records but does not evaluate.
        """
        return not self.parameters


def parse(source: bytes) -> Tree:
    """Parse a JavaScript source buffer."""
    return Parser(JAVASCRIPT).parse(source)


def read_bundle(path: Path) -> bytes:
    return path.read_bytes()


def _node_text(node: Node) -> str:
    raw = node.text
    assert raw is not None
    return raw.decode("utf-8", errors="replace")


def _parameter_names(node: Node) -> tuple[str, ...]:
    parameters = node.child_by_field_name("parameters")
    if parameters is None:
        return ()
    return tuple(
        _node_text(child) for child in parameters.named_children if child.type != "comment"
    )


def find_definitions(tree: Tree) -> list[Definition]:
    """Walk the whole tree collecting every ``owner.name = function`` assignment.

    Uses an explicit stack rather than recursion: the bundle nests deeply enough
    to blow Python's recursion limit.
    """
    found: list[Definition] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            definition = _as_definition(node)
            if definition is not None:
                found.append(definition)
        stack.extend(node.children)
    found.sort(key=lambda definition: definition.offset)
    return found


def _as_definition(node: Node) -> Definition | None:
    right = node.child_by_field_name("right")
    if right is None or right.type not in {"function_expression", "arrow_function"}:
        return None
    body = right.child_by_field_name("body")
    if body is None or body.type != "statement_block":
        return None

    left = node.child_by_field_name("left")
    if left is None or left.type != "member_expression":
        return None
    property_node = left.child_by_field_name("property")
    object_node = left.child_by_field_name("object")
    if property_node is None or object_node is None:
        return None

    return Definition(
        name=_node_text(property_node),
        owner=_node_text(object_node),
        body=body,
        parameters=_parameter_names(right),
        offset=node.start_byte,
    )


def find_module_aliases(tree: Tree) -> dict[str, str]:
    """Map each minified module object back to its Stencyl script name.

    The bundle labels every module with ``G.__name__ = "scripts.MonsterDefinitions"``.
    The single-letter aliases are reassigned by the minifier on every build, so the
    script name is the only stable way to address a module -- which matters for the
    sections that live on one, such as ``scripts.ItemDefinitions.make``.

    Returns:
        Alias to script name, e.g. ``{"G": "scripts.MonsterDefinitions"}``.
    """
    aliases: dict[str, str] = {}
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            if (
                left is not None
                and right is not None
                and right.type == "string"
                and left.type == "member_expression"
            ):
                property_node = left.child_by_field_name("property")
                object_node = left.child_by_field_name("object")
                if (
                    property_node is not None
                    and object_node is not None
                    and _node_text(property_node) == "__name__"
                    and object_node.type == "identifier"
                ):
                    aliases[_node_text(object_node)] = _node_text(right).strip("\"'")
        stack.extend(node.children)
    return aliases


def find_module_constants(tree: Tree) -> dict[str, dict[str, Node]]:
    """Collect ``Owner.NAME = <expression>`` assignments that are not functions.

    Sections reference their module's own constants -- the monster definitions set
    ``Type: G.MONSTER_TYPE``, declared elsewhere as ``G.MONSTER_TYPE = "Monster"``.
    Gathering them lets the evaluator resolve those references instead of failing on
    an unknown identifier.

    Returns:
        Owner alias, to constant name, to the unevaluated value node. Evaluation is
        left to the caller so that a constant we cannot evaluate only breaks the
        sections that actually use it.
    """
    constants: dict[str, dict[str, Node]] = {}
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            if (
                left is not None
                and right is not None
                and left.type == "member_expression"
                and right.type
                not in {"function_expression", "arrow_function", "class"}
            ):
                object_node = left.child_by_field_name("object")
                property_node = left.child_by_field_name("property")
                if (
                    object_node is not None
                    and property_node is not None
                    and object_node.type == "identifier"
                ):
                    owner = _node_text(object_node)
                    constants.setdefault(owner, {})[_node_text(property_node)] = right
        stack.extend(node.children)
    return constants


def index_by_name(definitions: list[Definition]) -> dict[str, list[Definition]]:
    """Group definitions by name.

    Names are not unique across the bundle -- the same helper is defined on several
    minified module objects -- so callers get every match and decide.
    """
    index: dict[str, list[Definition]] = {}
    for definition in definitions:
        index.setdefault(definition.name, []).append(definition)
    return index
