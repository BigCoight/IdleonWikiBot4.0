"""Achievements."""

from __future__ import annotations

from idleonwikibot.models.misc.achievement import Achievement
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load

#: Achievements come in fixed blocks, one per world, in world order.
PER_WORLD = 70


class AchievementRepo(Repository[Achievement]):
    sections = ("RegAchieves",)
    category = "Misc"

    def build(self) -> None:
        worlds = [str(name) for name in load("worlds").get("names", [])]
        rows = self.section()

        expected = len(worlds) * PER_WORLD
        if len(rows) > expected:
            self.version.problem(
                f"RegAchieves has {len(rows)} rows, more than the "
                f"{len(worlds)} known worlds account for ({expected}). A world "
                f"may need adding to overrides/tables/worlds.toml."
            )

        for index, row in enumerate(rows):
            block = index // PER_WORLD
            if block >= len(worlds):
                continue
            try:
                achievement = Achievement(
                    name=row[0],
                    quantity=row[1],
                    description=row[2],
                    rewards=row[3],
                    world=worlds[block],
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"RegAchieves row {index}: {error}")
                continue
            self.add(achievement.name, achievement)
