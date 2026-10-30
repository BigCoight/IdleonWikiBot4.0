"""The Gambit's bonuses."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.gambit.gambit_bonus import GambitBonus
from idleonwikibot.repos._core.across import Split
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class GambitBonusRepo(Repository[GambitBonus]):
    """``HolesInfo``'s ``GambitBonuses``, one ``value|grows|note|text`` string each, keyed by the bonus's position."""

    bonuses = Split(GambitBonus, "HolesInfo", "GambitBonuses", mark="|", position="index")
    place = Place("The Caverns", "Gambit")
