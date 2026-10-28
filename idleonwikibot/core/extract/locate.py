"""Find the game's data functions in the bundle.

**Sections are not located by regular expression.** Doing it that way needs a
hand-registered start string such as ``"JadeUpg = function ()"`` and a
heuristic end pattern, switched on which build this is. A registry of ~180
such entries is edited by hand, produces an empty string when a name changes,
and needs the bundle run through prettier first so the patterns match.

Here the bundle is parsed once with tree-sitter and the tree walked for
assignments of the shape ``<anything>.Name = function () { ... }``. Formatting is irrelevant, brace
matching is the parser's problem, and the result is a complete inventory rather than
only the sections someone remembered to register -- which is what makes the
version-to-version "what appeared this patch" report possible.

**A function the bundle writes as an object property is a different shape and
:func:`find_definitions` does not see one.** The game's event handlers are all
written that way -- ``_event_KILL: function (e, i, s) { ... }`` -- so there are
7,663 functions in the bundle that the assignment walk is blind to, 1,391 of
them events. :func:`find_property_definitions` is the second walk that finds
them, and it is deliberately not folded into the first: a data section is
recognised by taking no arguments, and 334 of those event handlers take none, so
one combined inventory would hand section extraction thousands of new candidates
that hold no data at all.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

import tree_sitter_javascript
from tree_sitter import Language, Node, Parser, Tree

from idleonwikibot.core.extract import nodes

JAVASCRIPT = Language(tree_sitter_javascript.language())


class Rooted(Protocol):
    """A parse tree's root, as the definition finders read it: a ``Tree``, or a node's own root."""

    @property
    def root_node(self) -> Node: ...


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

        Every data section is a zero-argument function. Ones taking arguments
        are engine logic (the ``_customBlock_*`` family), which the extractor
        records but does not evaluate.
        """
        return not self.parameters


def parse(source: bytes) -> Tree:
    """Parse a JavaScript source buffer."""
    return Parser(JAVASCRIPT).parse(source)


def read_bundle(path: Path) -> bytes:
    return path.read_bytes()


def _parameter_names(node: Node) -> tuple[str, ...]:
    parameters = node.child_by_field_name("parameters")
    if parameters is None:
        return ()
    return tuple(
        nodes.own_text(child) for child in parameters.named_children if child.type != "comment"
    )


def find_definitions(tree: Rooted) -> list[Definition]:
    """Every ``owner.name = function`` assignment, in the code's order.

    Found by a query rather than a walk in Python: four times faster on the
    bundle, and shared with the facts pass's other whole-bundle queries.
    """
    # Imported here: code_literals builds on this module.
    from idleonwikibot.core.extract.code_literals import matched_quietly

    found = [
        definition
        for one in matched_quietly(tree.root_node, DEFINED)
        if (definition := _as_definition(one["assignment"])) is not None
    ]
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
        name=nodes.own_text(property_node),
        owner=nodes.own_text(object_node),
        body=body,
        parameters=_parameter_names(right),
        offset=node.start_byte,
    )


def find_property_definitions(tree: Rooted) -> list[Definition]:
    """Every ``name: function (...) { body }`` the bundle writes as a property.

    The other half of the inventory. The game's event handlers reach the bundle
    this way and :func:`find_definitions` cannot see one of them, so anything
    asking what the bundle defines has to ask both.

    A property has no owner expression to read, so :attr:`Definition.owner` is
    empty rather than guessed -- the object literal it sits in is the actor's
    behaviour table, which is not a module alias and would not resolve as one.

    Returns:
        Every such definition, in source order. Names repeat: one handler is
        written once per actor that answers to it, and 1,391 definitions on 1.21
        spell 631 distinct names.
    """
    found: list[Definition] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "pair":
            definition = _as_property_definition(node)
            if definition is not None:
                found.append(definition)
        stack.extend(node.children)
    found.sort(key=lambda definition: definition.offset)
    return found


def _as_property_definition(node: Node) -> Definition | None:
    key = node.child_by_field_name("key")
    value = node.child_by_field_name("value")
    if key is None or value is None:
        return None
    if value.type not in {"function_expression", "arrow_function"}:
        return None
    body = value.child_by_field_name("body")
    if body is None or body.type != "statement_block":
        return None
    return Definition(
        # A property key is written bare, quoted or single-quoted, and the three
        # spellings name the same handler.
        name=nodes.own_text(key).strip("\"'"),
        owner="",
        body=body,
        parameters=_parameter_names(value),
        offset=node.start_byte,
    )


#: ``<identifier>.__name__ = "<string>"``.
NAMED = (
    "(assignment_expression left: (member_expression object: (identifier) @object"
    ' property: (property_identifier) @property) right: (string) @name (#eq? @property "__name__"))'
)

#: Every function assigned to a member: ``owner.name = function (...) {...}``.
DEFINED = (
    "(assignment_expression left: (member_expression) right: [(function_expression) (arrow_function)]) @assignment"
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
    # Imported here: code_literals builds on this module.
    from idleonwikibot.core.extract.code_literals import matched_quietly

    aliases: dict[str, str] = {}
    # An alias the minifier reuses keeps the name it is given first in the code.
    for one in sorted(matched_quietly(tree.root_node, NAMED), key=lambda one: one["object"].start_byte):
        aliases.setdefault(nodes.own_text(one["object"]), nodes.own_text(one["name"]).strip("\"'"))
    return aliases


def find_module_constants(tree: Tree) -> dict[str, dict[str, Node]]:
    """Collect ``Owner.NAME = <expression>`` assignments that are not functions.

    Sections reference their module's own constants -- the monster definitions set
    ``Type: G.MONSTER_TYPE``, declared elsewhere as ``G.MONSTER_TYPE = "Monster"``.
    Gathering them lets the evaluator resolve those references instead of failing on
    an unknown identifier.

    Returns:
        Owner alias, to constant name, to the unevaluated value node. Evaluation is
        left to the caller so that a constant nothing here can evaluate only
        breaks the sections that actually use it.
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
                    owner = nodes.own_text(object_node)
                    constants.setdefault(owner, {})[nodes.own_text(property_node)] = right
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
