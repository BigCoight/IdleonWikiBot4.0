"""Post office streak bonuses, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.models.world2.post_office_streak import PostOfficeStreak
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, RULE = "post_office_streak", "streak_bonus"

#: The streaks the table holds: the wiki's range. The rule repeats every 100.
STREAKS = range(5, 201, 5)


class PostOfficeStreakRepo(Repository[PostOfficeStreak]):
    """``OfficeboxOrders``' bonus chain at each streak, keyed by the streak.

    The chain reads the completed order's streak at
    ``PostOfficeInfo[1][slot][1]``; slot 0 is bound to each streak in turn.
    """

    sections = (FACTS,)
    category = "Worlds/2"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        for streak in STREAKS:
            bindings = {"PostOfficeInfo": [[], [[0, streak]]], "DNSM": {"h": {}}}
            try:
                bonus = rules[RULE].run("Complete", 0, bindings=bindings)
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            self.add(str(streak), PostOfficeStreak(streak=streak, bonus_boxes=int(bonus)))
