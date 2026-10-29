"""Which quests belong to the main story."""

from __future__ import annotations

from idleonwikibot.models._core.types import despace
from idleonwikibot.models.npcs.quests.quest_meta import MainQuestLine
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.places import Place


class MainQuestRepo(Repository[MainQuestLine]):
    """`MainQuests`, keyed by the NPC.

    Fifty-six NPCs, each with three lists of numbers, named by what the game
    draws from them: see :class:`MainQuestLine`.
    """

    # A table a later patch added is empty in an earlier build, not a fault in it. `NpcRepo` reads this
    # one for two flags on a quest, so refusing would cost every NPC of every capture older than the table.
    lines = KeyedSection(MainQuestLine, "MainQuests", optional=True, position="npc")
    place = Place("Quests")

    def build(self) -> None:
        for npc, line in self.lines.items():
            self.add(despace(npc), line)
