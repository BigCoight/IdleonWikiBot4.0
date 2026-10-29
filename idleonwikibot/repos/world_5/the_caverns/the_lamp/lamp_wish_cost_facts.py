"""The Lamp's curved wish costs, from ``Holes("LampWishCost")``."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.the_lamp.lamp_wish_costs import (
    LAMP_WISH_COSTS,
)
from idleonwikibot.models.world_5.the_caverns.the_lamp.lamp_wish_cost import LampWishCost
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class LampWishCostFacts(Repository[LampWishCost]):
    """``_customblocks.lamp_wish_costs``, a row per curved wish keyed by its place in the Lamp's list."""
    place = Place("The Caverns", "The Lamp")

    def build(self) -> None:
        found = self.fact(LAMP_WISH_COSTS)
        if found is None:
            return
        for wish, cost in found.root.items():
            self.add(wish, LampWishCost(
                base=cost.base,
                per=cost.per,
                power=cost.power,
                below=cost.below,
                wish=int(wish),
            ))
