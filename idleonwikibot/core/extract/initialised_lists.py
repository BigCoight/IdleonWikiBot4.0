"""The rows the game builds a save list from when the save holds none: ``if (0 == X.length) {...}``.

A new save loads no ``Sushi``; the game then fills it row by row, each row built on a scratch list and pushed::

    if (0 == a.engine.getGameAttribute("Sushi").length) {
        for (t = [], a.engine.gameAttributes.h.DummyList2 = t, i = 0; 120 > i;) i++, DummyList2.push(-1);
        for (Sushi.push(DummyList2), t = [], ..., i = 0; 50 > i;) i++, DummyList2.push(0);
        ...
    }

Read in the code's order: a push to the scratch list adds its value, as many times as its loop's bound where a
loop ``for (i = 0; N > i;) i++, ...`` runs it; a push of the scratch list to the save list closes a row. Any other
push, or a loop of another form, refuses the list.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    Literal,
    literal,
    strings_equal_to,
    text_of,
)
from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.nodes import call_arguments, unwrapped, walk
from idleonwikibot.overrides.constants import bot_parameter

#: The engine call reading a game attribute by name.
GET_ATTRIBUTE = "getGameAttribute"

#: The scratch list the game builds each row on.
SCRATCH = "DummyList2"

#: The call adding to a list, the property testing it empty, and the loop holding a repeated push.
PUSH, LENGTH, LOOP = "push", "length", "for_statement"

#: The characters of the code a refusal quotes.
QUOTED = bot_parameter(80, why="the start of the filling code a refusal names: enough to find the block")

#: A list's length when it is empty, as the test writes it.
EMPTY = "0"


def attribute_read(node: Node, source: bytes) -> str | None:
    """The game attribute ``node`` reads (``a.engine.getGameAttribute("Sushi")``), else None."""
    node = unwrapped(node)
    if node.type != "call_expression":
        return None
    function = node.child_by_field_name("function")
    called = function.child_by_field_name("property") if function is not None else None
    arguments = call_arguments(node)
    if called is None or text_of(called, source) != GET_ATTRIBUTE or len(arguments) != 1 or arguments[0].type != "string":
        return None
    value = literal(arguments[0], source)
    return value if isinstance(value, str) else None


def _is_empty_test(condition: Node, source: bytes, name: str) -> bool:
    """Whether ``condition`` is ``0 == <name>.length``."""
    test = unwrapped(condition)
    if test.type != "binary_expression" or text_of(test.child_by_field_name("operator") or test, source) != "==":
        return False
    left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
    if left is None or right is None or right.type != "member_expression" or text_of(left, source) != EMPTY:
        return False
    read, length = right.child_by_field_name("object"), right.child_by_field_name("property")
    return read is not None and length is not None and text_of(length, source) == LENGTH and attribute_read(read, source) == name


def initialiser(root: Node, source: bytes, name: str) -> Node | None:
    """The block the game runs to fill the save list ``name`` when it is empty; None where the code fills none
    (a build before the list).

    Raises:
        FactNotFound: If more than one ``if (0 == <name>.length)`` block fills it.
    """
    found: list[Node] = []
    for string in strings_equal_to(root, name):
        node = string.parent
        while node is not None and node.type != "if_statement":
            node = node.parent
        condition = node.child_by_field_name("condition") if node is not None else None
        if node is not None and condition is not None and _is_empty_test(condition, source, name):
            found.append(node)
    blocks = {one.start_byte: one for one in found}
    if not blocks:
        return None
    if len(blocks) > 1:
        raise FactNotFound(f"{len(blocks)} blocks fill an empty {name}, not one")
    body = next(iter(blocks.values())).child_by_field_name("consequence")
    if body is None:
        raise FactNotFound(f"the block filling {name} has no body")
    return body


def _times(push: Node, body: Node, source: bytes) -> int:
    """How often a push runs: its loop's bound ``N`` where it sits in the body of ``for (..., i = 0; N > i;) i++, ...``;
    once otherwise (a push in a loop's start runs once, before it).

    Raises:
        FactNotFound: If the push sits in the body of a loop of another form.
    """
    child, node = push, push.parent
    while node is not None and node != body:
        if node.type == LOOP and child == node.child_by_field_name("body"):
            condition = unwrapped(node.child_by_field_name("condition") or node)
            bound = condition.child_by_field_name("left")
            counter = condition.child_by_field_name("right")
            starts = text_of(node.child_by_field_name("initializer") or node, source)
            if bound is None or counter is None or not starts.rstrip(";").endswith(f"{text_of(counter, source)}=0"):
                raise FactNotFound(f"a loop of another form fills a list: `{text_of(node, source)[:QUOTED]}`")
            return int(literal(bound, source))
        child, node = node, node.parent
    return 1


def initialised_rows(root: Node, source: bytes, name: str) -> list[list[Literal]] | None:
    """The rows the game fills the empty save list ``name`` with, in order; None where the code fills none.

    Raises:
        FactNotFound: If the block pushes anything else, or leaves a row unpushed.
    """
    body = initialiser(root, source, name)
    if body is None:
        return None
    rows: list[list[Literal]] = []
    row: list[Literal] = []
    for node in walk(body):
        function = node.child_by_field_name("function") if node.type == "call_expression" else None
        method = function.child_by_field_name("property") if function is not None else None
        if function is None or method is None or text_of(method, source) != PUSH:
            continue
        target = attribute_read(function.child_by_field_name("object") or function, source)
        pushed = call_arguments(node)
        if target == SCRATCH and len(pushed) == 1:
            row.extend([literal(pushed[0], source)] * _times(node, body, source))
        elif target == name and len(pushed) == 1 and attribute_read(pushed[0], source) == SCRATCH:
            rows.append(row)
            row = []
        else:
            raise FactNotFound(f"the block filling {name} pushes `{text_of(node, source)[:QUOTED]}`")
    if row or not rows:
        raise FactNotFound(f"the block filling {name} leaves a row unpushed or pushes none")
    return rows
