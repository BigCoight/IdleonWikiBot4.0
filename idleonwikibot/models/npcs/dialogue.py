"""What an NPC says, and what it asks for."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.types import Count, DisplayText, Flag
from idleonwikibot.models.npcs.exp_type import ExpType


class NpcCustomRequirement(Model):
    """One condition a `Custom` quest checks.

    All 302 on 1.22 compare with `GreaterEqual`; the comparison is carried
    anyway, so a second kind appearing in a patch is visible rather than assumed
    away.
    """

    description: DisplayText
    target: DisplayText
    comparison: str
    start: DisplayText

    class Meta:
        match_on = "description"
        whole = True

    def render(self) -> str:
        return f"{self.description} {self.target}"


class Quest(Model):
    """One of an NPC's quests.

    Identified by ``index`` -- which of the NPC's dialogue lines it is -- rather
    than by its title. Keying quests on the title and falling back to the word
    `Filler` when a line has none makes two unnamed quests on one NPC collide.
    **The number is the identity the game gives; the name is an annotation** --
    the same reading a boss attack gets.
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
    #: The level the NPC asks for before it offers the quest: the `LevelReq`
    #: line whose ``NextIndex`` is this quest's line, and the track it is in
    #: (`ExpType`'s number). ``None`` where no such line leads to it.
    level_requirement: Count | None = None
    level_type: Count | None = None
    custom_requirements: list[NpcCustomRequirement] = []

    rewards: list[Component] = []

    #: True where finishing this once finishes it for every character.
    #: `AccountWideQuests` names the NPC and the dialogue index rather than the
    #: quest's own `internal_name`, which numbers differently -- Potti's quests
    #: are `Potti1`..`Potti7` at dialogue indices 3, 6, 9 and so on -- so the
    #: join is on the two the game itself uses. All 96 of its rows reach a
    #: quest that way.
    account_wide: Flag = False

    #: True where this quest is one of the NPC's main-story steps.
    #:
    #: From the middle list of `MainQuests`, which is the only part of that
    #: table the game reads per quest: an index in it draws `Qindicator2.png`
    #: above the NPC instead of the ordinary marker, and marks the entry in the
    #: quest journal with its own font and a `*` before the title. The other
    #: two lists are about the NPC rather than the quest and stay there.
    main_story: Flag = False

    class Meta:
        match_on = "index"
        hide = ("index", "internal_name", "no_space_index")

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
        hide = ("index", "next_index", "quest_index")

    def render(self) -> str:
        return str(self.text)
