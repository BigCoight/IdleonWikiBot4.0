"""What a Clamworks upgrade's next level costs, which the game keeps in ``_customBlock_Thingies``.

``Clam_Cost`` is run with ``t`` the upgrade's place on its page and ``i`` the page: 0 for the
Pearl upgrades, priced in pearls from the Clamworks' growth list, and 1 for the Scurgeworks,
priced in Scurge points from a list of one-point costs. Its other terms read the player's
levels and the discounts they have bought, which the table leaves out.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

CLAM_COST_RULE = rules_fact(
    "clam_cost_rule", "Thingies", ("Clam_Cost",),
    "what a Clamworks upgrade's next level costs, on the Pearl page and on the Scurgeworks page",
    place=Place("The Clamworks"),
)
