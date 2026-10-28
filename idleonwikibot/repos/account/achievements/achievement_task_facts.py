"""How each world's achievement task counts, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.account.achievements.achievement_tasks import ACHIEVEMENT_TASKS
from idleonwikibot.models.account.achievements.achievement_task import AchievementTask
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row.
ONLY = "count"


class AchievementTaskFacts(Repository[AchievementTask]):
    """One row, ``count``, from the ``achievement_tasks`` code fact.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("Achievements")

    def build(self) -> None:
        fact = self.fact(ACHIEVEMENT_TASKS)
        if fact is None:
            return
        self.add(ONLY, AchievementTask(task=fact.task, per_world=fact.per_world, counted=fact.counted,
                                       skipped=fact.skipped))
