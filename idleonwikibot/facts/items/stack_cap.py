"""The most any stack holds, the cap every item capacity is taken under."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

STACK_CAP = rules_fact(
    "stack_cap", "MaxCapacity", ("HardCappy",),
    "the most any stack holds, the cap every item capacity is taken under",
    place=Place("Items"),
)
