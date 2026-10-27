"""The Glacial Basement dungeon's jobs."""

from __future__ import annotations

from idleonwikibot.models.world_1.dungeons.dungeon_job import DungeonJob
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DungeonJobRepo(Repository[DungeonJob]):
    """`Dungeon3Jobs`, keyed by row position, which is the job's own number.

    The Ice Dollar Store beside the jobs is code, not a table, and is not here.
    """

    sections = ("Dungeon3Jobs",)
    place = Place("Dungeons")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                entry = DungeonJob.from_row(row, index=index)
            except ValueError as error:
                self.version.problem(f"Dungeon3Jobs row {index}: {error}")
                continue
            self.add(str(index), entry)
