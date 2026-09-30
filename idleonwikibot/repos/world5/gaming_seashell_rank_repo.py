"""The Elegant Seashell's ranks, run from the game's own rule."""

from __future__ import annotations

import math

from idleonwikibot.models.world5.gaming_seashell_rank import GamingSeashellRank
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, RULE = "gaming_rules", "ShellRankREQ"

#: The ranks the table holds: the wiki's range. The rule has no ceiling.
RANKS = range(1, 40)


class GamingSeashellRankRepo(Repository[GamingSeashellRank]):
    """``GamingStatType("ShellRankREQ", rank)`` per rank, keyed by the rank.

    The seashell rises a rank when ``GamingSprout[28][1]``, the plants evolved,
    is at least the requirement of the rank above.
    """

    sections = (FACTS,)
    category = "Worlds/5"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        for rank in RANKS:
            try:
                value = rules[RULE].run(rank, 0)
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            row = GamingSeashellRank(
                rank=rank, requirement=value, evolutions_required=math.ceil(value)
            )
            self.add(str(rank), row)
