"""How many Trophies each Weekly Battles difficulty pays, from the game's code."""

from __future__ import annotations

from idleonwikibot.models.weeklyboss.weekly_trophies import WeeklyTrophies
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "weekly_trophies"


class WeeklyTrophiesRepo(Repository[WeeklyTrophies]):
    """One row, ``trophies``, from the ``weekly_trophies`` code fact."""

    sections = (FACTS,)
    category = "Misc/WeeklyBoss"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is not None:
            self.add("trophies", WeeklyTrophies(**fact))
