"""Throwy Darts' rewards for bullseyes in a row."""

from __future__ import annotations

from idleonwikibot.facts.misc.darts_rules import DARTS_RULES
from idleonwikibot.models.misc.darts_streak import DartsStreak
from idleonwikibot.repos.base import Repository

#: The code fact holding the minigame's rules.
FACT = "darts_rules"


class DartsStreakRepo(Repository[DartsStreak]):
    """One row per streak reward, keyed by how many bullseyes in a row pay it."""
    category = "Misc"

    def build(self) -> None:
        found = self.fact(DARTS_RULES)
        if found is None:
            return
        for one in found.streak:
            try:
                row = DartsStreak.model_validate(one)
            except ValueError as error:
                self.version.problem(f"{type(self).__name__}: every {one.every}: {error}")
                continue
            self.add(str(row.every), row)
