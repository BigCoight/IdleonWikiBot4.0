"""One rank of the Elegant Seashell."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class GamingSeashellRank(Model):
    """The plant evolutions the Elegant Seashell needs to reach a rank."""

    rank: Count
    #: ``GamingStatType("ShellRankREQ", rank)``, the rule's own value.
    requirement: Numeric
    #: The least whole count of evolutions the game's ``>=`` accepts: the
    #: requirement rounded up.
    evolutions_required: Count
    #: The picture the Gaming screen draws the seashell with at this rank
    #: (``GamingItem3_<picture>``); None where the build's code could not be read.
    picture: Count | None = None

    class Meta:
        match_on = "rank"

    def render(self) -> str:
        return f"rank {self.rank}: {self.evolutions_required}"
