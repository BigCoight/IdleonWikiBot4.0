"""What an NPC says, and what it asks for."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.common.component import Component
from idleonwikibot.models.enums.exp_type import ExpType
from idleonwikibot.models.types import Count, DisplayText, Flag


class CustomRequirement(Model):
    """One condition a `Custom` quest checks.

    All 302 on 1.20a compare with `GreaterEqual`; the comparison is carried
    anyway, so a second kind appearing in a patch is visible rather than assumed
    away.
    """

    description: DisplayText
    target: DisplayText
    comparison: str
    start: DisplayText

    class Meta:
        leaf = True
        match_on = "description"

    def render(self) -> str:
        return f"{self.description} {self.target}"


class Quest(Model):
    """One of an NPC's quests.

    Identified by ``index`` -- which of the NPC's dialogue lines it is -- rather
    than by its title. 3.0 keyed quests on the title and fell back to the word
    `Filler` when a line had none, so two unnamed quests on one NPC collided.
    Decision 113 settled the same question for boss attacks the same way: the
    number is the identity the game gives, the name is an annotation.
    """

    index: Count
    #: The game's own name for the quest, e.g. `Woodsman1`.
    internal_name: str
    #: The title the quest log shows, from `SceneNPCquestInfo`.
    name: DisplayText = ""
    difficulty: Count = 0

    text: DisplayText = ""
    consume_items: Flag = False
    inventory_spaces_needed: Count = 0
    #: The dialogue line the NPC jumps to when there is no room for the reward.
    no_space_index: Count = 0

    #: What the quest asks for. An `ItemsAndSpaceRequired` quest lists items; a
    #: `Custom` one lists conditions. No quest has both.
    item_requirements: list[Component] = []
    custom_requirements: list[CustomRequirement] = []

    rewards: list[Component] = []

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.name or self.internal_name)


class DialogueLine(Model):
    """One line an NPC can say.

    Every line carries where it goes next, which is what makes the dialogue a
    graph rather than a list. A line that is a quest carries the quest's index
    so the two views can be joined without matching on text.
    """

    index: Count
    #: The game's own `addLine_` suffix -- `None`, `Custom`, `LevelReq` and so on.
    kind: str
    text: DisplayText
    next_index: Count

    #: Set on the 32 lines that gate on a skill level.
    level_requirement: Count | None = None
    level_type: ExpType | None = None

    #: The quest this line is, where it is one.
    quest_index: Count | None = None
    #: A title `SceneNPCquestInfo` gives this line. Two lines that are not
    #: quests carry one -- Scripticus's `Git Gud` and Desert Davey's task-board
    #: introduction -- so a title does not make a line a quest.
    name: DisplayText = ""

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.text)
