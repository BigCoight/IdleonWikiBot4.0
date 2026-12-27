"""Quest metadata the dialogue does not carry."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText


class MainQuestLine(Model):
    """What an NPC's quest marker shows, and which of its steps are the story.

    All three lists are used, and the bundle indexes them off the row it
    assigns to `_ListsFromCustMap`:

    * :attr:`main_story`, the middle and longest, holds the dialogue indices
      that are **main-story** steps. An index in it draws `Qindicator2.png`
      above the NPC instead of the ordinary marker, and marks that entry in the
      quest journal with its own font and a `*` before the title.
      `Quest.main_story` is this, joined on the NPC and the index -- 82 of its
      160 entries are a quest's index and the rest are ordinary dialogue lines,
      because the game compares it against the player's dialogue position
      rather than against a list of quests.
    * :attr:`blue_marker_from`'s first entry is the dialogue index at or past
      which the NPC shows `Qindicator6.png`, a blue `?`. Hence `99999` on the
      NPCs that never reach it, and `20` on Picnic Stowaway.
    * :attr:`marker` is a pair pushed into the dialogue system when a
      conversation starts; its second entry sets the marker's height through
      `setYForImage`.

    **One call site is enough where the site's own words name the value.**
    `setYForImage` says the marker's second entry is a sprite's height. What
    the blue marker means is recorded nowhere, so the reading *"the index past
    which this NPC is finished"* is this project's rather than the game's: the
    field is named for what it draws, and stays on the developer list.
    """

    npc: str
    #: The pair the game pushes into the dialogue system when a conversation
    #: starts. **The second element is passed to `setYForImage`** and sets how
    #: far up the marker sprite is drawn; the first is pushed alongside it and
    #: nothing observed reads it, so it is not called an X.
    marker: list[Count] = at(0)
    #: The dialogue indices that are main-story steps. An index here draws
    #: `Qindicator2.png` above the NPC instead of the ordinary marker and marks
    #: that entry in the journal with its own font and a `*`. Three call sites
    #: agree, and `Quest.main_story` is this joined on the NPC and the index.
    main_story: list[Count] = at(1)
    #: Its first entry is the dialogue position from which the NPC shows the blue `?`
    #: marker (`Qindicator6.png`) in place of its quest marker; what that marker means
    #: is not settled.
    blue_marker_from: list[Count] = at(2, asked=True)

    class Meta:
        width = 3
        match_on = "npc"

    def render(self) -> str:
        return f"{self.npc}: {len(self.main_story)} entries"


class AccountWideQuest(Model):
    """A quest whose completion counts once for the whole account.

    **The key is not the quest's internal name**, though it looks like one.
    `Potti1` here is the NPC's first *quest*, and the quest whose internal name
    is `Potti1` sits at dialogue index 3 -- the two number differently wherever
    an NPC's quests are not one per dialogue line. What joins is the pair the
    row carries as its own columns, `npc` and `quest_index`, and on those all 96 rows
    reach a quest `NpcRepo` already holds.

    `Quest.account_wide` is that join, so this table is not published on its
    own.
    """

    quest: str
    npc: DisplayText = at(0)
    #: Which of the NPC's dialogue entries holds the quest; it is marked complete for
    #: every character.
    quest_index: Count = at(1)
    #: `1` when completing it also moves every other character's conversation with the
    #: NPC on.
    shares_dialogue: Count | None = at(2, late=True, default=None)

    class Meta:
        match_on = "quest"
        hide = ("quest_index",)

    def render(self) -> str:
        return f"{self.quest} ({self.npc})"
