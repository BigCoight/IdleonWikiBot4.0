"""The chance to harvest a skilling node by efficiency over defence, and the items a hit gives.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.one.table_rules import HarvestRules
from idleonwikibot.repos._core.places import Place

HARVEST_RULES = Fact(
    name="harvest_rules",
    at=WHOLE_FILE,
    about="the chance to harvest a skilling node by efficiency over defence, and the items a hit gives",
    read=HarvestRules(),
    gives=Rules,
    place=Place("Skills"),
)
