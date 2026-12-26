"""Whether a god's bonus is in the Caverns' Pocket Divinity (``PocketDivOwned``).

The majik holds two gods, the first from a bonus above 0 and the second from one above 1; the page sets
that bonus and both gods (rows of ``GodsInfo``).
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

POCKET_DIVINITY_RULES = rules_fact(
    "pocket_divinity_rules", "Holes", ("PocketDivOwned",),
    "whether a god's link bonus is one the Pocket Divinity majik gives",
    page_inputs={"PocketDivOwned": {
        "bonus": 'Holes("CosmoBonusQTY",2,0)',
        "first": "Holes[11][29]",
        "second": "Holes[11][30]",
    }},
    place=Place("Divinity"),
)
