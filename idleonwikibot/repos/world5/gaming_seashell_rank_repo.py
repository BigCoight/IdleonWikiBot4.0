"""The Elegant Seashell's ranks, run from the game's own rule."""

from __future__ import annotations

import math

from idleonwikibot.models.world5.gaming_seashell_rank import GamingSeashellRank
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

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

    sections = (FACTS,)
    category = "Worlds/5"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        drawn = code_fact(self, PICTURES)
        for rank in RANKS:
            try:
                value = rules[RULE].run(rank, 0)
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            picture = None
            if drawn is not None:
                singles = int(drawn["singles"])
                picture = min(int(drawn["cap"]), min(singles, rank) + max(0, rank - singles) // int(drawn["every"]))
            row = GamingSeashellRank(
                rank=rank, requirement=value, evolutions_required=math.ceil(value), picture=picture
            )
            self.add(str(rank), row)
