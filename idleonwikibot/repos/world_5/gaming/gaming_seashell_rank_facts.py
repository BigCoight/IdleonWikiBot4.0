"""The Elegant Seashell's ranks, run from the game's own rule."""

from __future__ import annotations

import math

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_5.gaming.gaming_pictures import SEASHELL_PICTURES
from idleonwikibot.facts.world_5.gaming.gaming_rules import GAMING_RULES
from idleonwikibot.models.world_5.gaming.gaming_seashell_rank import GamingSeashellRank
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

RULE = "ShellRankREQ"

#: The ranks the table holds, as the game stores them: from the first, which
#: needs nothing, past the last picture's first rank. The rule has no ceiling.
#: The screen shows a stored rank plus one ("Rank_" + (rank + 1)).
RANKS = bot_parameter(range(0, 45), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class GamingSeashellRankFacts(Repository[GamingSeashellRank]):
    """``GamingStatType("ShellRankREQ", rank)`` per rank, keyed by the rank.

    The seashell rises a rank when ``GamingSprout[28][1]``, the plants evolved,
    is at least the requirement of the rank above. Each rank's picture is
    ``min(cap, min(singles, rank) + floor(max(0, rank - singles) / every))``,
    from the ``seashell_pictures`` fact.
    """
    place = Place("Gaming")

    def build(self) -> None:
        rules = self.rules(GAMING_RULES)
        if rules is None:
            return
        drawn = self.fact(SEASHELL_PICTURES)
        for rank in RANKS:
            try:
                value = rules[RULE].run(rank, 0)
            except RuleRefused as error:
                self.refused(f"{GAMING_RULES.name}", error)
                return
            picture = None
            if drawn is not None:
                singles = int(drawn.singles)
                picture = min(int(drawn.cap), min(singles, rank) + max(0, rank - singles) // int(drawn.every))
            row = GamingSeashellRank(
                rank=rank, requirement=value, evolutions_required=math.ceil(value), picture=picture
            )
            self.add(str(rank), row)
