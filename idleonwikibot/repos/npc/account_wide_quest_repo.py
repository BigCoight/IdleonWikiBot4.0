"""The quests that count once for the whole account."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.npc.quest_meta import AccountWideQuest
from idleonwikibot.repos.base import Repository


class AccountWideQuestRepo(Repository[AccountWideQuest]):
    """`AccountWideQuests`, keyed by the quest's internal name.

    Ninety-five quests nothing had read. The key is the same string
    `QuestNameRepo` and `NpcRepo` carry, so it joins to both directly.
    """

    sections = ("AccountWideQuests",)
    category = "Npc"

    def build(self) -> None:
        entries: Any = self.section()
        if not isinstance(entries, dict):
            self.version.problem(
                f"AccountWideQuests is a {type(entries).__name__}, not the "
                f"quest-to-detail mapping this repository reads"
            )
            return
        for quest, row in entries.items():
            try:
                self.add(str(quest), AccountWideQuest.from_row(row, quest=str(quest)))
            except ValueError as error:
                self.version.problem(f"AccountWideQuests[{quest}]: {error}")
