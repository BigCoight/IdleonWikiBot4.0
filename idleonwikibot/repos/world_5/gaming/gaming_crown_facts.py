"""How a Royale plant's crown is picked once one is found."""

from __future__ import annotations

from idleonwikibot.facts.world_5.gaming.gaming_shop_rules import GAMING_CROWNS
from idleonwikibot.models.world_5.gaming.gaming_crowns import GamingCrowns
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row's key.
ONLY = "crowns"


class GamingCrownFacts(Repository[GamingCrowns]):
    """``_customblocks.gaming_crowns``: one row, keyed ``crowns``."""
    place = Place("Gaming")

    def build(self) -> None:
        found = self.fact(GAMING_CROWNS)
        if found is not None:
            self.add(ONLY, found)
