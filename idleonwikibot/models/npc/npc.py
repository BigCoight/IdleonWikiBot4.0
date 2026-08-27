"""One NPC: what it is, what it says, and what it asks."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.npc.dialogue import DialogueLine, Quest
from idleonwikibot.models.npc.npc_head import NpcHead


class Npc(Model):
    """An NPC, its whole script, and the quests inside it.

    ``dialogue`` is every line in order and ``quests`` the ordered subset that
    are quests, joined to the script by `Quest.index`. Both views are kept
    because the wiki shows both: the script as a conversation, the quests as a
    table.
    """

    internal_name: str
    name: str
    head: NpcHead | None = None
    dialogue: list[DialogueLine] = []
    quests: list[Quest] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.quests)} quests, {len(self.dialogue)} lines"
