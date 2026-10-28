"""The Gaming snail's rank names."""

from __future__ import annotations

from idleonwikibot.facts.world_5.gaming.snail_ranks import SNAIL_RANKS
from idleonwikibot.models.world_5.gaming.gaming_snail_rank import GamingSnailRank
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class GamingSnailRankFacts(Repository[GamingSnailRank]):
    """``_customblocks.snail_ranks``, one row per snail level, keyed by the level.

    The names are the gaming screen's own list (see
    :mod:`facts.world_5.gaming.snail_ranks`), indexed by ``GamingSprout[32][1]``, the
    snail's level; every level the list names is a row.
    """
    place = Place("Gaming")

    def build(self) -> None:
        found = self.fact(SNAIL_RANKS)
        if found is None:
            return
        for level, name in enumerate(found.names):
            try:
                row = GamingSnailRank(level=level, name=name)
            except ValueError as error:
                self.version.problem(f"{SNAIL_RANKS.name} {level}: {error}")
                continue
            self.add(str(level), row)
