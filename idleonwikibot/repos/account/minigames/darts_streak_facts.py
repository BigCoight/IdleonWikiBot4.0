"""Throwy Darts' rewards for bullseyes in a row."""

from __future__ import annotations

from idleonwikibot.facts.account.minigames.darts_rules import DARTS_RULES
from idleonwikibot.models.account.minigames.darts_streak import DartsStreak
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DartsStreakFacts(Repository[DartsStreak]):
    """One row per streak reward, keyed by how many bullseyes in a row pay it."""
    place = Place("Minigames")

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
