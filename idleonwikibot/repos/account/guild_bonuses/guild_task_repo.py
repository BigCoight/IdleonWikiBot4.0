"""The guild tasks."""

from __future__ import annotations

from idleonwikibot.models.account.guild_bonuses.guild_task import GuildTask
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class GuildTaskRepo(Repository[GuildTask]):
    """`GuildGPtasks`, keyed by the task's name.

    Twenty-six tasks that nothing had read, beside the guild bonuses that were
    already ported. Keyed by name: the daily and weekly variants are separate
    rows with separate names.
    """

    rows = Section(GuildTask, "GuildGPtasks")
    place = Place("Guild Bonuses")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
