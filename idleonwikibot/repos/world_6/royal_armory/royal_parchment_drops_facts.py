"""What killing the Parchment monster drops, by the killer's class, from the kill handler."""

from __future__ import annotations

from idleonwikibot.facts.world_6.royal_armory.royal_parchment_drops import (
    ROYAL_PARCHMENT_DROPS,
)
from idleonwikibot.models.world_6.royal_armory.royal_parchment_drops import (
    RoyalParchmentDrops,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row's key.
KEY = "parchments"


class RoyalParchmentDropsFacts(Repository[RoyalParchmentDrops]):
    """`_customblocks.royal_parchment_drops`, one row: the Royal Guardian's
    Parchment and every other class's, on the monster that drops them."""

    place = Place("Royal Armory")

    def build(self) -> None:
        found = self.fact(ROYAL_PARCHMENT_DROPS)
        if found is not None:
            self.add(KEY, found)

    def row(self) -> RoyalParchmentDrops | None:
        """The row, or None for a build that predates the drops."""
        return self.get(KEY)
