"""An Anvil point's cost in monster drops by the points bought with them, and the most drops buy.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.one.table_rules import AnvilRules
from idleonwikibot.repos._core.places import Place


class AnvilRulesRulesRecord(Rules):
    """The ``anvil_rules`` record: its rules, and what it holds beside them."""

    cap: int

ANVIL_RULES = Fact(
    name="anvil_rules",
    at=WHOLE_FILE,
    about="an Anvil point's cost in monster drops by the points bought with them, and the most drops buy",
    read=AnvilRules(),
    gives=AnvilRulesRulesRecord,
    place=Place("Anvil"),
)
