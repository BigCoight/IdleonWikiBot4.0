"""The gravel the well's next opal costs, by the opals bought (``WellOpal_cost``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import CAVERN_RULES
from idleonwikibot.repos._core.declared import Stepped, SteppedRepo
from idleonwikibot.repos._core.places import Place


class WellOpalCostRepo(SteppedRepo):
    """The next opal's cost at each count bought, as the screen rounds it."""

    place = Place("The Caverns", "The Well")
    stepped = Stepped(CAVERN_RULES, "WellOpal_cost", shown="round")
