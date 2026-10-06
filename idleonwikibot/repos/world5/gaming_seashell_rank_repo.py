"""The Elegant Seashell's ranks, run from the game's own rule."""

from __future__ import annotations

import math

from idleonwikibot.facts.rules import RuleRefused
from idleonwikibot.facts.world5.gaming_pictures import SEASHELL_PICTURES
from idleonwikibot.facts.world7.table_rules import GAMING_RULES
from idleonwikibot.models.world5.gaming_seashell_rank import GamingSeashellRank
from idleonwikibot.repos.base import Repository

FACT, RULE = "gaming_rules", "ShellRankREQ"
#: The record of which picture each rank is drawn with.
PICTURES = "seashell_pictures"

#: The ranks the table holds, as the game stores them: from the first, which
#: needs nothing, past the last picture's first rank. The rule has no ceiling.
#: The screen shows a stored rank plus one ("Rank_" + (rank + 1)).
RANKS = range(0, 45)


class GamingSeashellRankRepo(Repository[GamingSeashellRank]):
    """``GamingStatType("ShellRankREQ", rank)`` per rank, keyed by the rank.

    The seashell rises a rank when ``GamingSprout[28][1]``, the plants evolved,
    is at least the requirement of the rank above. Each rank's picture is
    ``min(cap, min(singles, rank) + floor(max(0, rank - singles) / every))``,
    from the ``seashell_pictures`` fact.
    """
    category = "Worlds/5"

    def build(self) -> None:
        rules = self.rules(GAMING_RULES)
        if rules is None:
            return
        drawn = self.fact(SEASHELL_PICTURES)
        for rank in RANKS:
            try:
                value = rules[RULE].run(rank, 0)
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            picture = None
            if drawn is not None:
                singles = int(drawn.singles)
                picture = min(int(drawn.cap), min(singles, rank) + max(0, rank - singles) // int(drawn.every))
            row = GamingSeashellRank(
                rank=rank, requirement=value, evolutions_required=math.ceil(value), picture=picture
            )
            self.add(str(rank), row)
