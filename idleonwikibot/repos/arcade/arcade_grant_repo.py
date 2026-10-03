"""What each Arcade reward hands out, from the code that grants it."""

from __future__ import annotations

from idleonwikibot.models.arcade.arcade_grant import ArcadeGrant
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "arcade_grants"


class ArcadeGrantRepo(Repository[ArcadeGrant]):
    """One row per reward id the Arcade's grant event names, keyed by the id."""

    sections = (FACTS,)
    category = "Arcade"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is None:
            return
        for reward, grant in fact["grants"].items():
            try:
                row = ArcadeGrant(id=reward, **grant)
            except ValueError as error:
                self.version.problem(f"{FACT} {reward}: {error}")
                continue
            self.add(reward, row)
