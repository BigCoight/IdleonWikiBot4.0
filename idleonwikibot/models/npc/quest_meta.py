"""Quest metadata the dialogue does not carry."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText


class MainQuestLine(Model):
    """What an NPC's quest marker shows, and which of its steps are the story.

    **Read from the game, 2026-09-06.** All three lists are used, and the
    bundle indexes them off the row it assigns to `_ListsFromCustMap`:

    * `x2`, the middle and longest, holds the dialogue indices that are
      **main-story** steps. An index in it draws `Qindicator2.png` above the
      NPC instead of the ordinary marker, and marks that entry in the quest
      journal with its own font and a `*` before the title. `Quest.main_story`
      is this, joined on the NPC and the index -- 82 of its 160 entries are a
      quest's index and the rest are ordinary dialogue lines, because the game
      compares it against the player's dialogue position rather than against a
      list of quests.
    * `x3[0]` is the dialogue index at or past which the NPC shows
      `Qindicator6.png`. Hence `99999` on the NPCs that never run out, and `20`
      on Picnic Stowaway.
    * `x1` is a pair pushed into the dialogue system when a conversation
      starts; `x1[1]` sets the marker's height through `setYForImage`.

    **One call site is enough where the site's own words name the value, and
    the count is not the test.** `x1[1]` goes to `setYForImage`, so the game
    itself says the value is a sprite's vertical position and the field is
    named. `x3[0]` is compared to decide which `Qindicator` file is drawn, and
    what indicator 6 means is recorded nowhere -- so the reading *"the index
    past which this NPC is finished"* is this project's rather than the game's,
    and it
    stays a position and stays on the developer list.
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
    x3: list[Count] = at(2)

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
    row carries as its own columns, `npc` and `x1`, and on those all 96 rows
    reach a quest `NpcRepo` already holds.

    `Quest.account_wide` is that join, so this table is not published on its
    own.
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
