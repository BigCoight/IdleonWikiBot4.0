"""The Bell's improvement methods."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.the_bell.bell_method import BellMethod
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BellMethodRepo(Repository[BellMethod]):
    """``HolesInfo``'s method texts with their base costs and multipliers, keyed by the method's position.
    The texts fix the rows; the cost entry runs on past them with values no rule reads, which are not rows."""

    methods = Across(BellMethod, "HolesInfo", position="index", description="BellMethodTexts",
                     base_cost="BellCosts", building_multiplier="BellMethodsQTY")
    place = Place("The Caverns", "The Bell")
