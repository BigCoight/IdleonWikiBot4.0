"""The Harp's strings."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.the_harp.harp_string import HarpString
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class HarpStringRepo(Repository[HarpString]):
    """``HolesInfo``'s string texts beside their level bonuses, keyed by the string's position."""

    strings = Across(HarpString, "HolesInfo", position="index", text="HarpStringTexts",
                     level_bonus_per_level="HarpStringLVbonus")
    place = Place("The Caverns", "The Harp")
