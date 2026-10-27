"""WeeklyBattleRules: weekly Battles' constants: the trophies and the digit tasks."""

from __future__ import annotations

from idleonwikibot.facts.weeklyboss.weekly_digit_tasks import WEEKLY_DIGIT_TASKS
from idleonwikibot.facts.weeklyboss.weekly_trophies import WEEKLY_TROPHIES
from idleonwikibot.models.world_2.weekly_battles.weekly_trophies import WeeklyTrophies
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.published import published

#: The one row's key: the primary's.
KEY = "trophies"


class WeeklyBattleRules(Combined[WeeklyTrophies]):
    """Weekly Battles' constants: the trophies and the digit tasks. One row, under the primary's key."""

    primary = published(WEEKLY_TROPHIES)
    joins = (
        Join(published(WEEKLY_DIGIT_TASKS), key=KEY),
    )
