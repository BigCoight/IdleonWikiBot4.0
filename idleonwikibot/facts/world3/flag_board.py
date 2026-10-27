"""The Construction board's shape, from the screen that draws it.

The cog board draws its main slots ``96 > e`` at ``x = 188 + 47 * (t - 12 *
Math.floor(t / 12))``, twelve to a row, and, once Research opens them, its tiny
slots ``24 > e`` from slot ``96 + t``, at ``x = 157 + 592 * Math.floor(t / 12)``:
two columns of twelve, one either side. A new account's ``FlagUnlock`` starts
the board's centre open (``-11``)::

    28 <= (i = e++) && 31 >= i || 40 <= i && 43 >= i || ... ? FlagUnlock.push(-11)

so those slots need no flag.

Each value is read from the syntax tree of the loop that draws or opens the
slots: a loop's bound, the number its slot is offset by, and the divisor of
its row or column.
"""

from __future__ import annotations

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, strings_equal_to
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: ``Math.floor(t / N)``: a row or column's divisor.
FLOOR = (
    "((call_expression function: (member_expression property: (property_identifier) @f)"
    ' arguments: (arguments (binary_expression left: (identifier) right: (number) @n))) (#eq? @f "floor"))'
)
#: ``t - N * Math.floor(...)``: a row's multiplier.
WITHIN_ROW = (
    '(binary_expression left: (identifier) operator: "-" right: (binary_expression left: (number) @n'
    " right: (call_expression)))"
)
#: ``this._DRI2 = N + t``: the first tiny slot.
TINY_FROM = (
    "((assignment_expression left: (member_expression property: (property_identifier) @p)"
    ' right: (binary_expression left: (number) @from)) (#eq? @p "_DRI2"))'
)
#: ``lo <= i`` and ``hi >= i``: one opened range's ends.
LOWS = '(binary_expression left: (number) @n operator: "<=")'
HIGHS = '(binary_expression left: (number) @n operator: ">=")'


def _enclosing(node: Node, kind: str) -> Node | None:
    current = node.parent
    while current is not None and current.type != kind:
        current = current.parent
    return current


def _first(node: Node, query: str, source: bytes) -> int:
    found = sorted(matches(node, query), key=lambda one: one["n"].start_byte)
    if not found:
        raise FactNotFound(f"the cog board's loop at byte {node.start_byte} has no {query[:40]}")
    return int(literal(found[0]["n"], source))


def _bound(loop: Node, source: bytes) -> int:
    """``N`` of a loop ``for (...; N > e;)``."""
    condition = loop.child_by_field_name("condition")
    test = condition.named_children[0] if condition is not None and condition.type == "expression_statement" else condition
    left = test.child_by_field_name("left") if test is not None else None
    if left is None:
        raise FactNotFound(f"the cog board's loop at byte {loop.start_byte} has no bound")
    return int(literal(left, source))


def _loops(root: Node, image: str, holds: str) -> list[Node]:
    """Every loop drawing ``image`` whose code names ``holds``."""
    found = {}
    for one in strings_equal_to(root, image):
        loop = _enclosing(one, "for_statement")
        if loop is not None and strings_equal_to(loop, holds):
            found[(loop.start_byte, loop.end_byte)] = loop
    return list(found.values())


def _once(found: set[tuple[int, ...]], what: str) -> tuple[int, ...]:
    if len(found) != 1:
        raise FactNotFound(f"the cog board's {what} is drawn {len(found)} ways, not one")
    return found.pop()


def read_flag_board(root: Node, source: bytes) -> Record:
    """``{"main": n, "perRow": n, "tiny": n, "tinyFrom": n, "perColumn": n, "open": [slot, ...]}``.

    Raises:
        FactNotFound: If the main or tiny slots' drawing, or the open centre,
            is not found once.
    """
    main, per_row = _once(
        {(_bound(loop, source), _first(loop, WITHIN_ROW, source)) for loop in _loops(root, "CogSq1.png", "FlagUnlock")},
        "main board",
    )
    tiny, tiny_from, per_column = _once(
        {
            (_bound(loop, source), int(literal(start["from"], source)), _first(loop, FLOOR, source))
            for loop in _loops(root, "CogSq_S0.png", "CogSq_S1.png")
            for start in matches(loop, TINY_FROM)
        },
        "tiny column",
    )
    opened = _once(
        {
            tuple(
                slot
                for low, high in zip(
                    sorted(int(literal(one["n"], source)) for one in matches(choice, LOWS)),
                    sorted(int(literal(one["n"], source)) for one in matches(choice, HIGHS)),
                    strict=False,
                )
                for slot in range(low, high + 1)
            )
            for loop in _opening_loops(root)
            for choice in [loop.child_by_field_name("body")]
            if choice is not None
        },
        "open centre",
    )
    if not opened:
        raise FactNotFound("the cog board's open centre names no slot")
    return {"main": main, "perRow": per_row, "tiny": tiny, "tinyFrom": tiny_from, "perColumn": per_column,
            "open": list(opened)}


def _opening_loops(root: Node) -> list[Node]:
    """The loops a new account's ``FlagUnlock`` is filled in: under a test of
    its length, pushing ``-11`` or ``0``."""
    found = {}
    for one in strings_equal_to(root, "FlagUnlock"):
        loop = _enclosing(one, "for_statement")
        test = _enclosing(loop, "if_statement") if loop is not None else None
        condition = test.child_by_field_name("condition") if test is not None else None
        if loop is None or condition is None or not strings_equal_to(condition, "FlagUnlock"):
            continue
        body = loop.child_by_field_name("body")
        if body is not None and any(
            one["n"].parent is not None and one["n"].parent.type == "unary_expression"
            for one in matches(body, "(arguments (unary_expression (number) @n))")
        ):
            found[(loop.start_byte, loop.end_byte)] = loop
    return list(found.values())


class FlagBoardRecord(Model):
    """The ``flag_board`` record."""

    main: int
    per_row: int
    tiny: int
    tiny_from: int
    per_column: int
    open_: list[int] = Field(alias='open')


FLAG_BOARD = Fact(
    name="flag_board",
    at=WHOLE_FILE,
    about="the Construction board's slots, its tiny columns and the centre a new account starts with open",
    read=read_flag_board,
    gives=FlagBoardRecord,
)
