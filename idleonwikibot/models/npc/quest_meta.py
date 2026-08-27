"""Quest metadata the dialogue does not carry."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText


class MainQuestLine(Model):
    """Which of an NPC's quests belong to the main story.

    Three lists per NPC and nothing says what any of them is for. The middle one
    is much the longest and holds numbers in an NPC's quest range, so it reads
    like the quests themselves; the outer two are one or two values each, one of
    which is always 99999. None of that is evidence, so all three keep neutral
    names and are asked about.
    """

    npc: str
    x1: list[Count] = at(0)
    x2: list[Count] = at(1)
    x3: list[Count] = at(2)

    class Meta:
        width = 3
        match_on = "npc"

    def render(self) -> str:
        return f"{self.npc}: {len(self.x2)} entries"


class AccountWideQuest(Model):
    """A quest whose completion counts once for the whole account.

    Keyed by the quest's own internal name, which is the same string
    `QuestNameRepo` and `NpcRepo` carry.
    """

    quest: str
    npc: DisplayText = at(0)
    x1: Count = at(1)
    x2: Count = at(2)

    class Meta:
        width = 3
        match_on = "quest"

    def render(self) -> str:
        return f"{self.quest} ({self.npc})"
