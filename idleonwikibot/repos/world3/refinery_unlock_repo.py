"""What each refinery salt costs to unlock, from the refinery screen's own list."""

from __future__ import annotations

from idleonwikibot.models.world3.refinery_unlock import RefineryUnlock
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "refinery_unlocks"


class RefineryUnlockRepo(Repository[RefineryUnlock]):
    """One row per salt, keyed by the salt from 0, from the ``refinery_unlocks`` code fact."""

    sections = (FACTS,)
    category = "Worlds/3"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is None:
            return
        for salt, cost in enumerate(fact["costs"]):
            self.add(str(salt), RefineryUnlock(salt=salt, cost=cost))
