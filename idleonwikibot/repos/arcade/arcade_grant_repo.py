"""What each Arcade reward hands out, from the code that grants it."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import as_record
from idleonwikibot.facts.arcade.arcade_grants import ARCADE_GRANTS
from idleonwikibot.models.arcade.arcade_grant import ArcadeGrant
from idleonwikibot.repos.base import Repository

FACT = "arcade_grants"


class ArcadeGrantRepo(Repository[ArcadeGrant]):
    """One row per reward id the Arcade's grant event names, keyed by the id."""
    category = "Arcade"

    def build(self) -> None:
        fact = self.fact(ARCADE_GRANTS)
        if fact is None:
            return
        for reward, grant in fact.grants.items():
            try:
                row = ArcadeGrant(id=reward, **as_record(grant))
            except ValueError as error:
                self.version.problem(f"{FACT} {reward}: {error}")
                continue
            self.add(reward, row)
