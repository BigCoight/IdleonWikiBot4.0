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

from idleonwikibot.core.extract.facts import Block, Fact, Record
from idleonwikibot.facts.rules import Rules
from idleonwikibot.facts.shapes.chain import Chain, ChainRead
from idleonwikibot.facts.shapes.rules import ExpressionRule, RuleSet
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


POST_OFFICE_STREAK = Fact(
    name="post_office_streak",
    at=Block("OfficeboxOrders"),
    about="the bonus boxes a completed post office order gives by its streak",
    read=RuleSet(
        {
            "streak_bonus": ExpressionRule(
                "the streak's bonus boxes",
                (("0", "=="), ("PostOfficeInfo",), ("%", "100", "?")),
                kind="ternary_expression",
                parameters=True,
            ),
        },
        block="OfficeboxOrders",
    ),
    gives=Rules,
)

