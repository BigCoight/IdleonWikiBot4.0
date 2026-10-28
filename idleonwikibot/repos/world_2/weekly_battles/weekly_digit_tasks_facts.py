"""The ``weekly_digit_tasks`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_2.weekly_battles.weekly_digit_tasks import (
    WEEKLY_DIGIT_TASKS,
)
from idleonwikibot.models.world_2.weekly_battles.weekly_digit_tasks import (
    WeeklyDigitTasks,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class WeeklyDigitTasksFacts(OneRowFacts[WeeklyDigitTasks]):
    """``weekly_digit_tasks``, published as one row, ``digit_tasks``: which Weekly Battles tasks count
    digits, and getLOG's divisor.
    """

    source_fact = WEEKLY_DIGIT_TASKS
    key = "digit_tasks"
    place = Place("Weekly Battles")
