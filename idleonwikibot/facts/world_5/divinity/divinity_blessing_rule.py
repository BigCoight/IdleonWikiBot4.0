"""A god's blessing by its level, and the factor one god's is scaled by from the character's own skill efficiency.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

DIVINITY_BLESSING_RULE = rules_fact(
    "divinity_blessing_rule", "Divinity", ("BlesssBonus",),
    "a god's blessing by its level, and the factor one god's is scaled by from the character's own skill efficiency",
    place=Place("Divinity"),
)
