"""A ``for`` loop whose variable takes a known run of whole numbers."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.index_expressions import walk
from idleonwikibot.core.extract.nodes import own_text

#: How far a loop may run before its slots stop being worth enumerating. A
#: `for (i = 0; 100000 > i;)` over a save container is walking something other
#: than a fixed set of named slots, and writing a hundred thousand rows into the
#: universe would drown every slot anybody could name.
WIDEST_LOOP = 512


@dataclass(frozen=True, slots=True)
class LoopRange:
    """A ``for`` whose variable takes a known run of whole numbers."""

    variable: str
    first: int
    #: One past the last, the way ``range`` is written.
    stop: int
    #: Names inside the body that take the variable's value -- ``var t = e++``,
    #: which is how the compiler writes a counted loop. Without these the index
    #: mentions a name the loop header never declares and nothing resolves.
    aliases: frozenset[str] = frozenset()

    @property
    def names(self) -> frozenset[str]:
        return frozenset({self.variable}) | self.aliases

    def bindings(self) -> Iterator[dict[str, int]]:
        for value in range(self.first, self.stop):
            yield dict.fromkeys(self.names, value)


def loop_range(loop: Node) -> LoopRange | None:
    """What this ``for`` fixes its variable to, or ``None`` where nothing does.

    Both ends have to be literal. ``for (i = 0; save.Holes.length > i;)`` walks a
    run whose length is in the player's file, so the slots it reaches are
    whatever that account happens to hold -- which is not a fact about the game.
    """
    initialiser = loop.child_by_field_name("initializer")
    condition = loop.child_by_field_name("condition")
    if initialiser is None or condition is None:
        return None
    starts = _starts(initialiser)
    if not starts:
        return None
    compared = _compared(condition)
    if compared is None:
        return None
    variable, stop = compared
    if variable not in starts:
        return None
    first = starts[variable]
    if stop <= first or stop - first > WIDEST_LOOP:
        return None
    body = loop.child_by_field_name("body")
    aliases: frozenset[str] = _aliases(body, variable) if body is not None else frozenset()
    return LoopRange(variable, first, stop, aliases)


def _starts(initialiser: Node) -> dict[str, int]:
    """``{name: value}`` for every ``name = <literal>`` the header sets."""
    found: dict[str, int] = {}
    for node in walk(initialiser):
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
        if value.type != "number" or not own_text(value).isdigit():
            continue
        found[own_text(name)] = int(own_text(value))
    return found


def _compared(condition: Node) -> tuple[str, int] | None:
    """``(variable, one past the last)`` for ``i < 9`` and ``9 > i`` alike."""
    test = condition
    if test.type == "expression_statement" and test.named_children:
        test = test.named_children[0]
    if test.type != "binary_expression":
        return None
    operator = test.child_by_field_name("operator")
    left = test.child_by_field_name("left")
    right = test.child_by_field_name("right")
    if operator is None or left is None or right is None:
        return None
    written = own_text(operator)
    if left.type == "identifier" and right.type == "number":
        if written not in ("<", "<=") or not own_text(right).isdigit():
            return None
        return own_text(left), int(own_text(right)) + (1 if written == "<=" else 0)
    if right.type == "identifier" and left.type == "number":
        if written not in (">", ">=") or not own_text(left).isdigit():
            return None
        return own_text(right), int(own_text(left)) + (1 if written == ">=" else 0)
    return None


def _aliases(body: Node, variable: str) -> frozenset[str]:
    """Names the body binds to the loop variable's current value.

    ``for (e = 0; 9 > e;) { var t = e++; … x[t] … }`` is how the compiler writes
    a counted loop, and ``t`` is the loop variable under another name. A *prefix*
    ``++e`` is not: it is the next value, and one off by one in a slot number is
    a wrong name that looks exactly like a right one.
    """
    found: set[str] = set()
    for node in walk(body):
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
        if value.type == "identifier" and own_text(value) == variable:
            found.add(own_text(name))
            continue
        if value.type == "update_expression" and _is_postfix(value, variable):
            found.add(own_text(name))
    return frozenset(found)


def _is_postfix(update: Node, variable: str) -> bool:
    argument = update.child_by_field_name("argument")
    if argument is None or argument.type != "identifier":
        return False
    if own_text(argument) != variable:
        return False
    return bool(update.children) and update.children[0].type == "identifier"
