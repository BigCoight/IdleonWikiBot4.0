"""WeeklyBattleRules: weekly Battles' constants: the trophies and the digit tasks."""

from __future__ import annotations

from idleonwikibot.models.world_2.weekly_battles.weekly_trophies import WeeklyTrophies
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_2.weekly_battles.weekly_digit_tasks_facts import (
    WeeklyDigitTasksFacts,
)
from idleonwikibot.repos.world_2.weekly_battles.weekly_trophies_facts import (
    WeeklyTrophiesFacts,
)

#: The one row's key: the primary's.
KEY = "trophies"


class WeeklyBattleRules(Combined[WeeklyTrophies]):
    """Weekly Battles' constants: the trophies and the digit tasks. One row, under the primary's key."""

    primary = WeeklyTrophiesFacts
    joins = (
        Join(WeeklyDigitTasksFacts, key=KEY),
    )
