"""The Glacial Basement dungeon's jobs."""

from __future__ import annotations

from idleonwikibot.models.world_1.dungeons.dungeon_job import DungeonJob
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class DungeonJobRepo(Repository[DungeonJob]):
    """`Dungeon3Jobs`, keyed by row position, which is the job's own number.

    The Ice Dollar Store beside the jobs is code, not a table, and is not here.
    """

    rows = Section(DungeonJob, "Dungeon3Jobs", position="index")
    place = Place("Dungeons")

    def build(self) -> None:
        self.add_rows(self.rows)
