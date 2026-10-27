"""The quests that count once for the whole account."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.npcs.quests.quest_meta import AccountWideQuest
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class AccountWideQuestRepo(Repository[AccountWideQuest]):
    """`AccountWideQuests`, keyed by a per-NPC quest number.

    The key reads like a quest's internal name and is not one: it counts the
    NPC's quests, where the internal name counts differently again. `NpcRepo`
    joins on the `npc` and `quest_index` columns instead -- the NPC and the dialogue
    index -- which reaches a carried quest for all 96 rows.
    """

    sections = ("AccountWideQuests",)
    place = Place("Quests")

    def build(self) -> None:
        # A table a later patch added is empty in an earlier build, not a fault
        # in it. `NpcRepo` reads this one for two flags on a quest, so raising
        # here would cost every NPC of every capture older than the table.
        if not self.sections_present():
            return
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
