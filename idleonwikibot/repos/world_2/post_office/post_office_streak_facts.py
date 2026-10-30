"""Post office streak bonuses, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_2.post_office.post_office_streak import POST_OFFICE_STREAK
from idleonwikibot.models.world_2.post_office.post_office_streak import PostOfficeStreak
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

RULE = "streak_bonus"

#: The streaks the table holds: the wiki's range. The rule repeats every 100.
STREAKS = bot_parameter(range(5, 201, 5), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class PostOfficeStreakFacts(Repository[PostOfficeStreak]):
    """``OfficeboxOrders``' bonus chain at each streak, keyed by the streak.

    The chain reads the completed order's streak at
    ``PostOfficeInfo[1][slot][1]``; slot 0 is bound to each streak in turn.
    """
    place = Place("Post Office")

    def build(self) -> None:
        rules = self.rules(POST_OFFICE_STREAK)
        if rules is None:
            return
        for streak in STREAKS:
            bindings: dict[str, Evaluated] = {"PostOfficeInfo": [[], [[0, streak]]], "DNSM": {"h": {}}}
            try:
                bonus = rules[RULE].run("Complete", 0, bindings=bindings)
            except RuleRefused as error:
                self.refused(f"{POST_OFFICE_STREAK.name}", error)
                return
            self.add(str(streak), PostOfficeStreak(streak=streak, bonus_boxes=int(bonus)))
