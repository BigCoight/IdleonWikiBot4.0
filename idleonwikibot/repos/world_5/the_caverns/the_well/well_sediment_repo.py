"""The Well's sediments."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.well_sediment import WellSediment
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class WellSedimentRepo(Repository[WellSediment]):
    """``HolesInfo``'s ``SedimentMax``, keyed by the sediment's position."""

    sediments = Across(WellSediment, "HolesInfo", position="index", rocks_to_clear="SedimentMax")
    place = Place("The Caverns", "The Well", plumbing=True)
