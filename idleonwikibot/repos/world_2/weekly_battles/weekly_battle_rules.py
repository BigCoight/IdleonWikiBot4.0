"""WeeklyBattleRules: weekly Battles' constants: the trophies and the digit tasks."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.world_2.weekly_battles.weekly_trophies import WeeklyTrophies
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.weekly_battles.weekly_digit_tasks_facts import (
    WeeklyDigitTasksFacts,
)
from idleonwikibot.repos.world_2.weekly_battles.weekly_trophies_facts import (
    WeeklyTrophiesFacts,
)

#: The one row's key: the primary's.
KEY = "trophies"


class WeeklyBattleRulesRow(WeeklyTrophies):
    """Weekly Battles' constants in one row: the trophies and the digit tasks."""

    tasks: list[Count] | None = None
    log_divisor: Numeric | None = None


class WeeklyBattleRules(Combined[WeeklyBattleRulesRow]):
    """Weekly Battles' constants: the trophies and the digit tasks. One row, under the primary's key."""

    primary = WeeklyTrophiesFacts
    place = Place("Weekly Battles", plumbing=True)
    joins = (
        Join(WeeklyDigitTasksFacts, key=KEY),
    )
