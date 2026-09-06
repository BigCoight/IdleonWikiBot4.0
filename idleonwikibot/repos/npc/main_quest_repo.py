"""Which quests belong to the main story."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.npc.quest_meta import MainQuestLine
from idleonwikibot.repos.base import Repository

#: A row is three lists, and nothing says what any of them is for.
LISTS = 3


class MainQuestRepo(Repository[MainQuestLine]):
    """`MainQuests`, keyed by the NPC.

    Fifty-six NPCs, each with three lists of numbers, and nothing had read it.
    What the three are is not stated anywhere, so they are carried as they are
    and asked about rather than guessed at.
    """

    sections = ("MainQuests",)
    category = "Npc"

    def build(self) -> None:
        # A table a later patch added is empty in an earlier build, not a fault
        # in it. `NpcRepo` reads this one for two flags on a quest, so raising
        # here would cost every NPC of every capture older than the table.
        if not self.sections_present():
            return
        entries: Any = self.section()
        if not isinstance(entries, dict):
            self.version.problem(
                f"MainQuests is a {type(entries).__name__}, not the "
                f"NPC-to-quests mapping this repository reads"
            )
            return
        for npc, lists in entries.items():
            if len(lists) != LISTS:
                self.version.problem(
                    f"MainQuests[{npc}] holds {len(lists)} list(s); every other "
                    f"entry holds {LISTS}"
                )
                continue
            try:
                entry = MainQuestLine.from_row(lists, npc=str(npc))
            except ValueError as error:
                self.version.problem(f"MainQuests[{npc}]: {error}")
                continue
            self.add(str(npc).replace("_", " ").strip(), entry)
