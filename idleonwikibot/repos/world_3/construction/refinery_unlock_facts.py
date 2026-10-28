"""What each refinery salt costs to unlock, from the refinery screen's own list."""

from __future__ import annotations

from idleonwikibot.facts.world_3.construction.refinery_unlocks import REFINERY_UNLOCKS
from idleonwikibot.models.world_3.construction.refinery_unlock import RefineryUnlock
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class RefineryUnlockFacts(Repository[RefineryUnlock]):
    """One row per salt, keyed by the salt from 0, from the ``refinery_unlocks`` code fact."""
    place = Place("Construction")

    def build(self) -> None:
        fact = self.fact(REFINERY_UNLOCKS)
        if fact is None:
            return
        for salt, cost in enumerate(fact.costs):
            self.add(str(salt), RefineryUnlock(salt=salt, cost=cost))
