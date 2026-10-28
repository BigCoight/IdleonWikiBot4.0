"""The gravel the well's next opal costs, by the opals bought (``WellOpal_cost``)."""

from __future__ import annotations

from idleonwikibot.facts.world5.hole.cavern_rules import CAVERN_RULES
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.declared import Stepped, SteppedRepo
from idleonwikibot.repos._core.places import Place

#: The opals bought before the next, as the page lists them.
OPALS = bot_parameter(range(0, 18), why="the opals the page lists, a bound of the bot's own")


class WellOpalCostRepo(SteppedRepo):
    """The next opal's cost at each count bought, as the screen rounds it."""

    place = Place("The Caverns", "The Well")
    stepped = Stepped(CAVERN_RULES, "WellOpal_cost", slot="Well opals bought", steps=OPALS, shown="round")
