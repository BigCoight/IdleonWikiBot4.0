"""A Tome line's share and points by the player's quantity, and the test that the line is open.

``TomePTS`` reads the line's quantity only through ``TomePCT``, and ``TomePCT`` counts nothing for a line
``isTomeUnlocked`` finds shut: the account level the Tome screen holds, under the line's ``TomeLvReq``. A page
sets both: the quantity is its ``L``, the account level ``accountLevel``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

#: The player's quantity of a line, as ``TomePCT`` reads it.
QUANTITY = "DNSM.h.TomeQTY[t]"

#: The account level the Tome screen holds, as ``isTomeUnlocked`` reads it.
ACCOUNT_LEVEL = 'PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229")._GenInfo[83]'

TOME_POINTS = rules_fact(
    "tome_points_rules", "Summoning", ("TomePCT", "TomePTS", "isTomeUnlocked"),
    "a Tome line's share and points by the player's quantity, and whether the line is open at an account level",
    page_inputs={"TomePTS": {"L": QUANTITY, "accountLevel": ACCOUNT_LEVEL}},
    place=Place("Tome"),
)
