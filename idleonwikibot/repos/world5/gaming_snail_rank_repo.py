"""The Gaming snail's rank names."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_snail_rank import GamingSnailRank
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "snail_ranks"


class GamingSnailRankRepo(Repository[GamingSnailRank]):
    """``_customblocks.snail_ranks``, one row per snail level, keyed by the level.

    The names are the gaming screen's own list (see
    :mod:`facts.world5.snail_ranks`), indexed by ``GamingSprout[32][1]``, the
    snail's level; every level the list names is a row.
    """

    sections = (FACTS,)
    category = "Worlds/5"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for level, name in enumerate(found["names"]):
            try:
                row = GamingSnailRank(level=level, name=name)
            except ValueError as error:
                self.version.problem(f"{FACT} {level}: {error}")
                continue
            self.add(str(level), row)
