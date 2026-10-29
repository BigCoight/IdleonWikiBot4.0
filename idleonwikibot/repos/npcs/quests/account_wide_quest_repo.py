"""The quests that count once for the whole account."""

from __future__ import annotations

from idleonwikibot.models.npcs.quests.quest_meta import AccountWideQuest
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.places import Place


class AccountWideQuestRepo(Repository[AccountWideQuest]):
    """`AccountWideQuests`, keyed by a per-NPC quest number.

    The key reads like a quest's internal name and is not one: it counts the
    NPC's quests, where the internal name counts differently again. `NpcRepo`
    joins on the `npc` and `quest_index` columns instead -- the NPC and the dialogue
    index -- which reaches a carried quest for all 96 rows.
    """

    # A table a later patch added is empty in an earlier build, not a fault in it. `NpcRepo` reads this
    # one for two flags on a quest, so refusing would cost every NPC of every capture older than the table.
    quests = KeyedSection(AccountWideQuest, "AccountWideQuests", optional=True, position="quest")
    place = Place("Quests")

    def build(self) -> None:
        self.add_rows(self.quests)
