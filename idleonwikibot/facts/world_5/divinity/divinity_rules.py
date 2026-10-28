"""An offering's cost and odds by divines pleased, and the Divinity level each style opens at.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

DIVINITY_RULES = rules_fact(
    "divinity_rules", "Divinity", ("OfferingCost", "OfferingOdds", "StyleLvReq"),
    "an offering's cost and odds by divines pleased, and the Divinity level each style opens at",
    place=Place("Divinity"),
)
