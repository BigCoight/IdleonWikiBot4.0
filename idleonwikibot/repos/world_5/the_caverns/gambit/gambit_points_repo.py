"""Each Gambit bonus at the page's Gambit Points (``GambitBonuses``)."""

from __future__ import annotations

from idleonwikibot.facts.world5.hole.gambit_rules import GAMBIT_RULES
from idleonwikibot.repos._core.declared import Priced, PricedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.gambit.gambit_bonus_repo import (
    GambitBonusRepo,
)


class GambitPointsRepo(PricedRepo):
    """Each bonus by the player's Gambit Points, keyed as `GambitBonusRepo`."""

    place = Place("The Caverns", "Gambit")
    priced = Priced(GAMBIT_RULES, "GambitBonuses", over=GambitBonusRepo, args=("index",), input="gambitPoints")
