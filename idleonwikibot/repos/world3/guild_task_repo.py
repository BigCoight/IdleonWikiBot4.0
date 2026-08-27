"""The guild tasks."""

from __future__ import annotations

from idleonwikibot.models.world3.guild_task import GuildTask
from idleonwikibot.repos.base import Repository


class GuildTaskRepo(Repository[GuildTask]):
    """`GuildGPtasks`, keyed by the task's name.

    Twenty-six tasks that nothing had read, beside the guild bonuses that were
    already ported. Keyed by name: the daily and weekly variants are separate
    rows with separate names.
    """

    sections = ("GuildGPtasks",)
    category = "Worlds/3"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                task = GuildTask.from_row(row)
            except ValueError as error:
                self.version.problem(f"GuildGPtasks row {index}: {error}")
                continue
            self.add(str(task.name), task)
