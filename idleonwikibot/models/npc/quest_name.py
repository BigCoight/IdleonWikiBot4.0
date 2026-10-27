"""The title and difficulty the quest log shows for a quest."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class QuestName(Model):
    """A quest's title, and which of an NPC's dialogue lines it belongs to.

    `SceneNPCquestInfo` is four columns: the title, the NPC, a number, and the
    NPC's dialogue line. The join to the dialogue is exact -- all 346 quests in
    `scripts.DialogueDefinitions` have a row here and every row points at a real
    line -- so nothing about this is inferred except what the third column means.

    The third column is read as the quest's difficulty, which is how the wiki
    shows it. **Nothing in the bundle confirms it** -- no logic rule reads the
    section at all -- so the column is on the developer question list.
    """

    npc: str
    #: Which of the NPC's dialogue lines this quest is, from 0.
    dialogue_index: Count
    #: The game's own name for the quest -- `Woodsman1` -- from
    #: `SceneNPCquestOrder`, whose *n*th entry names the quest this row's
    #: *n*th row describes. That is the same string `NpcRepo` carries on a
    #: quest, so the two tables join directly rather than by position.
    internal_name: str = ""
    #: Whether the quest can be handed in again for its reward.
    reclaimable: bool = False
    name: DisplayText
    difficulty: Count

    class Meta:
        match_on = "name"
        hide = ("dialogue_index", "internal_name")

    def render(self) -> str:
        return str(self.name)
