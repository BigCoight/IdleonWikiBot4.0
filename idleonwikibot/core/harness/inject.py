"""Where to put the one line that makes the game's own scope reachable.

The rule functions are declared inside a module closure with no reference out
of it. Nothing evaluated in the page can read a closed-over variable, so the
harness inserts a single accessor *inside* that closure::

    function (name) { return eval(name); }

A direct ``eval`` keeps its enclosing scope, so calling it later with ``"m"``
returns the live object carrying 41 of the game's rule functions.

**Finding the scope is the whole of this module, and it is done with the parser.**
The obvious approach -- look for ``$scripts.N=function(K,fa){(function(K,T){``
-- works on exactly one build. The compiler renames everything: the objects
holding the rule functions are ``x k Xe q v p m`` here and different letters in
the next patch, and the entry point's parameters are renamed with them. A
pattern written around today's names would silently find nothing after patch
day, which is the failure this codebase has hit three times in other costumes.

What does not change is the *shape*: somewhere there is an assignment
``<receiver>._customBlock_<Name> = function``, and ``<receiver>`` is declared by
one of the functions enclosing it. That function is the module scope, and its
body is where the accessor goes. Two enclosing functions above it declare
nothing of the sort, which is why "the nearest enclosing function" is not the
rule and "the nearest one that declares the receiver" is.
"""

from __future__ import annotations

import re

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes

#: The prefix on every one of the game's rule functions.
BLOCK = "_customBlock_"

#: Where the text assigns one of them.
ASSIGNED = re.compile(rb"\._customBlock_\w+\s*=\s*function")

#: Node types that open a new variable scope.
FUNCTIONS = frozenset(
    {"function_expression", "function_declaration", "arrow_function", "method_definition"}
)

#: The accessor. Deliberately one expression and deliberately tiny: everything
#: else the harness needs is done from outside, so that what runs inside the
#: game's own scope is as close to nothing as it can be.
ACCESSOR = (
    "globalThis.__wikibotScope=function(__asked){"
    "try{return eval(__asked)}catch(__failed){return undefined}};"
)


class NoScope(Exception):
    """The bundle has no module scope of the shape this expects."""


def rule_assignments(tree: Tree, source: bytes) -> list[tuple[Node, str]]:
    """Every ``X._customBlock_Y = function`` in the bundle, with its receiver.

    The text says where to look and the tree says what is there: walking the whole
    tree for these few hundred nodes takes seconds a call.
    """
    found: list[tuple[Node, str]] = []
    for at in ASSIGNED.finditer(source):
        node = tree.root_node.descendant_for_byte_range(at.start(), at.start() + 1)
        while node is not None and node.type != "assignment_expression":
            node = node.parent
        if node is None:
            continue
        left = node.child_by_field_name("left")
        if left is None or left.type != "member_expression":
            continue
        prop = left.child_by_field_name("property")
        obj = left.child_by_field_name("object")
        if prop is None or obj is None or obj.type != "identifier":
            continue
        if nodes.text(prop, source).startswith(BLOCK):
            found.append((node, nodes.text(obj, source)))
    return found


def receivers(tree: Tree, source: bytes) -> dict[str, int]:
    """The objects the game hangs its rule functions on, and how many each has.

    Discovered rather than named. On the build this was written against:
    ``{"v": 46, "k": 42, "m": 41, "p": 40, "q": 33, "x": 33, "Xe": 2}``.
    """
    counted: dict[str, int] = {}
    for _node, name in rule_assignments(tree, source):
        counted[name] = counted.get(name, 0) + 1
    return counted


def _declares(function: Node, name: str, source: bytes) -> bool:
    """Whether this function's own body declares ``name`` with ``var``.

    Its own body, not a nested function's: a name declared inside a function
    further in is a different variable, and treating it as this scope's would
    put the accessor somewhere it cannot see the module.
    """
    body = function.child_by_field_name("body")
    if body is None:
        return False
    stack = [body]
    while stack:
        node = stack.pop()
        if node.type == "variable_declarator":
            identifier = node.child_by_field_name("name")
            if identifier is not None and nodes.text(identifier, source) == name:
                return True
        if node.type in FUNCTIONS and node is not function:
            continue
        stack.extend(node.children)
    return False


def scope_offset(tree: Tree, source: bytes) -> int:
    """The byte just inside the module scope, where the accessor goes.

    Raises:
        NoScope: If no ``_customBlock_`` assignment is found, or none of its
            enclosing functions declares its receiver. Either means the bundle
            no longer has the shape this rests on, which is a finding worth
            stopping for rather than a case to work around.
    """
    for node, receiver in rule_assignments(tree, source):
        walking: Node | None = node
        while walking is not None:
            walking = walking.parent
            if walking is None or walking.type not in FUNCTIONS:
                continue
            if not _declares(walking, receiver, source):
                continue
            body = walking.child_by_field_name("body")
            if body is None:
                continue
            # `body.start_byte` is the `{` itself.
            return body.start_byte + 1
    raise NoScope(
        f"No function encloses a {BLOCK}* assignment and declares its receiver. "
        f"The bundle's shape has changed."
    )
