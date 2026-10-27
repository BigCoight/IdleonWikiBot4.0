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

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.facts.rules import Rules
from idleonwikibot.facts.shapes.chain import Chain, ChainRead
from idleonwikibot.facts.world7.table_rules import sub_expression
from idleonwikibot.models._core.base import Model


def _tiers(chain: ChainRead) -> Record:
    return {"tiers": [{"below": one.below, "value": one.value} for one in chain.steps]}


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
    # The chain that tests the rarest tier first, at a draw below 1e-8.
    read=Chain(holds=1e-8, record=_tiers),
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
        ("0", "=="), ("PostOfficeInfo",), ("%", "100", "?"), kind="ternary_expression",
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

