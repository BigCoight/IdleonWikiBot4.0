"""Two tables the game writes as a chain of tests: sailing chest tiers and post office streaks.

**Sailing chests.** ``_customBlock_AddChest`` draws a number, divides it by the
captain's and artifact's luck, and sets the chest's tier by the first
threshold the draw is under::

    1e-8 > r ? tier = 5 : 23e-5 > r ? tier = 4 : ... : .2 > r ? tier = 1 : tier = 0

The thresholds are the table, so they are read as literals, in order
(``sailing_chest_tiers``).

**Post office streaks.** ``_customBlock_OfficeboxOrders`` gives a completed
order bonus boxes by its streak ``s``::

    0 == s % 100 ? bonus = 9 : 0 == s % 50 ? bonus = 5 : ... : bonus = 0

stored as the expression (``post_office_streak``), for a repository to run for
each streak.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.evaluate import parse_number
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.facts.rules import Rules
from idleonwikibot.facts.world7.table_rules import sub_expression
from idleonwikibot.models.base import Model


def assigned_chain(node: Node, source: bytes) -> list[dict[str, Any]]:
    """``a > r ? x = 5 : b > r ? x = 4 : x = 0`` as ``[{"below": a, "value": 5}, ..., {"below": None, "value": 0}]``.

    Raises:
        FactNotFound: If a step is not ``number > draw`` with a literal assigned.
    """
    steps: list[dict[str, Any]] = []
    node = unwrapped(node)
    while node.type == "ternary_expression":
        condition = unwrapped(_field(node, "condition"))
        left = unwrapped(_field(condition, "left")) if condition.type == "binary_expression" else None
        operator = text_of(_field(condition, "operator"), source) if left is not None else ""
        if left is None or left.type != "number" or operator != ">":
            raise FactNotFound(f"`{text_of(condition, source)[:80]}` is not `number > draw`")
        below = float(parse_number(text_of(left, source)))
        steps.append({"below": below, "value": _assigned(_field(node, "consequence"), source)})
        node = unwrapped(_field(node, "alternative"))
    steps.append({"below": None, "value": _assigned(node, source)})
    if len(steps) < 2:
        raise FactNotFound(f"`{text_of(node, source)[:80]}` is not a chain")
    return steps


def _assigned(node: Node, source: bytes) -> Any:
    node = unwrapped(node)
    if node.type != "assignment_expression":
        raise FactNotFound(f"`{text_of(node, source)[:80]}` assigns nothing")
    return literal(unwrapped(_field(node, "right")), source)


def _field(node: Node, name: str) -> Node:
    child = node.child_by_field_name(name)
    if child is None:
        raise FactNotFound(f"a {node.type} with no {name}")
    return child


def read_chest_tiers(body: Node, source: bytes) -> Record:
    """``{"tiers": [{"below", "value"}, ...]}``, the draw's thresholds from the rarest tier.

    Raises:
        FactNotFound: If no chain, or more than one, begins ``1e-8 > draw``.
    """
    chains = [
        one["chain"]
        for one in matches(
            body,
            '((ternary_expression condition: (binary_expression left: (number) @first)) @chain'
            ' (#eq? @first "1e-8"))',
        )
    ]
    outermost = [one for one in chains if not any(other != one and other.start_byte <= one.start_byte < other.end_byte for other in chains)]
    if len(outermost) != 1:
        raise FactNotFound(f"AddChest: {len(outermost)} tier chains, not one")
    return {"tiers": assigned_chain(outermost[0], source)}


class Tier(Model):
    """One of ``SailingChestTiersRecord.tiers``."""

    below: float | None
    value: int


class SailingChestTiersRecord(Model):
    """The ``sailing_chest_tiers`` record."""

    tiers: list[Tier]


SAILING_CHEST_TIERS = Fact(
    name="sailing_chest_tiers",
    at=Block("AddChest"),
    about="the draw below which a sailing chest reaches each tier",
    read=read_chest_tiers,
    gives=SailingChestTiersRecord,
)


def read_post_office_streak(body: Node, source: bytes) -> Record:
    """The bonus-box chain of a completed order, as a rule over its streak.

    The chain sits in the branch for ``"Complete"`` or ``"CompleteAuto"``, and
    reads the order's slot through the function's second parameter; the rule's
    inputs are the function's parameters, the key first.

    Raises:
        FactNotFound: If the chain is not found exactly once.
    """
    function = body.parent
    parameters = function.child_by_field_name("parameters") if function else None
    if parameters is None:
        raise FactNotFound("OfficeboxOrders is not a function")
    chain = sub_expression(
        body, source, "the streak's bonus boxes",
        "^0==.*PostOfficeInfo.*%100[?]", kind="ternary_expression",
    )
    return {
        "block": "OfficeboxOrders",
        "rules": {
            "streak_bonus": {
                "inputs": [text_of(one, source) for one in parameters.named_children],
                "statements": [],
                "expression": chain,
            }
        },
    }


POST_OFFICE_STREAK = Fact(
    name="post_office_streak",
    at=Block("OfficeboxOrders"),
    about="the bonus boxes a completed post office order gives by its streak",
    read=read_post_office_streak,
    gives=Rules,
)

