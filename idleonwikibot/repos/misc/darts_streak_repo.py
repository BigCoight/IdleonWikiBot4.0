"""Throwy Darts' rewards for bullseyes in a row."""

from __future__ import annotations

from idleonwikibot.models.misc.darts_streak import DartsStreak
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The code fact holding the minigame's rules.
FACT = "darts_rules"


class DartsStreakRepo(Repository[DartsStreak]):
    """One row per streak reward, keyed by how many bullseyes in a row pay it."""

    sections = (FACTS,)
    category = "Misc"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for one in found["streak"]:
            try:
                row = DartsStreak.model_validate(one)
            except ValueError as error:
                self.version.problem(f"{type(self).__name__}: every {one.get('every')}: {error}")
                continue
            self.add(str(row.every), row)
