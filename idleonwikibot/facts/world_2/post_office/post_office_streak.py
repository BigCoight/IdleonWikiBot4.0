"""The bonus boxes a completed post office order gives by its streak."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.rules import ExpressionRule, RuleSet
from idleonwikibot.repos._core.places import Place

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
    place=Place("Post Office"),
)
