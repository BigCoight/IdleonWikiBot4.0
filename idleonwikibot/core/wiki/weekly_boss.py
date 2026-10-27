"""The weekly bosses, and which of the week's tasks each one can ask for.

One page for all nine. A boss's requirements are three of the twenty-five
weekly tasks, and the page names each by the single letter its icon uses --
which is what the template draws.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.enemies.numbers import positional as number
from idleonwikibot.repos.world_2.weekly_battles.weekly_boss_repo import WeeklyBossRepo
from idleonwikibot.repos.world_2.weekly_battles.weekly_task_repo import WeeklyTaskRepo


def pages(source: Source) -> list[tuple[str, str]]:
    """All nine bosses on one page."""
    tasks = source.repo(WeeklyTaskRepo)
    rows = []
    for _key, boss in source.repo(WeeklyBossRepo).items():
        icons = "".join(
            template.inline("WeeklyBoss/Req", str(found.icon))
            for index in boss.task_indices
            if (found := tasks.get(str(index))) is not None
        )
        rows.append(
            template.block(
                "WeeklyBoss",
                [
                    ("requirements", icons),
                    ("health", boss.health),
                    ("healthmulti", number(boss.health_multiplier)),
                ],
                lead=("name", boss.name),
            )
        )
    return [("WeeklyBossRepo", "".join(rows))]
