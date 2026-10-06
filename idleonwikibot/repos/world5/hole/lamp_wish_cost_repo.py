"""The Lamp's curved wish costs, from ``Holes("LampWishCost")``."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import as_record
from idleonwikibot.facts.world5.hole.lamp_wish_costs import LAMP_WISH_COSTS
from idleonwikibot.models.world5.hole.lamp_wish_cost import LampWishCost
from idleonwikibot.repos.base import Repository

FACT = "lamp_wish_costs"


class LampWishCostRepo(Repository[LampWishCost]):
    """``_customblocks.lamp_wish_costs``, a row per curved wish keyed by its place in the Lamp's list."""
    category = "Worlds/5/Hole"

    def build(self) -> None:
        found = self.fact(LAMP_WISH_COSTS)
        if found is None:
            return
        for wish, cost in found.root.items():
            self.add(wish, LampWishCost(wish=int(wish), **as_record(cost)))
