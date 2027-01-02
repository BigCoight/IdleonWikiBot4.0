"""One NPC: what it is, what it says, what it asks, and where it stands."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.npcs.dialogue import DialogueLine, Quest
from idleonwikibot.models.npcs.npc_head import NpcHead
from idleonwikibot.models.npcs.npc_place import NpcPlace


class Npc(Model):
    """An NPC, its whole script, the quests inside it, and the maps it is on.

    ``dialogue`` is every line in order and ``quests`` the ordered subset that
    are quests, joined to the script by `Quest.index`. Both views are kept
    because the wiki shows both: the script as a conversation, the quests as a
    table.

    **There are two answers to where an NPC is and they are not interchangeable.**
    ``head.location`` is what the wiki says, held by hand in
    `overrides/tables/npc_heads.toml` and nowhere in the game's data; it is a
    single string, it is missing for 29 of the 121 NPCs, and where it is present
    it is the only record of a scrape nothing can regenerate. ``derived_maps``
    is worked out here from the game's own data, one entry per map, empty where
    nothing places the NPC. Neither corrects the other and neither is written
    from the other: where they disagree the disagreement is the finding.
    """

    internal_name: str
    name: str
    head: NpcHead | None = None
    dialogue: list[DialogueLine] = []
    quests: list[Quest] = []
    #: Every map the game's own data places this NPC in, each saying which
    #: source placed it. Empty for an NPC nothing places, which is the right
    #: answer for 9 of them and never a nearest guess.
    derived_maps: list[NpcPlace] = []

    class Meta:
        match_on = "name"
        #: **`derived_maps` is this project's, not the game's.** It is worked
        #: out here
        #: from the game's data, and `NpcPlace.evidence` records what the
        #: working rested on -- an actor on the map, a row in the main-NPC
        #: table, or both. A patch note saying `Bort` gained `Blunder Hills`
        #: with `Evidence: actor` reports this project's inference as though
        #: the game had announced it, and the reader cannot tell which they are
        #: being told.
        #:
        #: The field is still exported, and the disagreement between it and
        #: `head.location` is still the finding it was written to be. It is the
        #: *patch note* that has no business carrying it.
        hide = ("derived_maps", "internal_name")
        #: A quest's words are the line of dialogue it is given in.
        follows = {"dialogue": ("quests",)}

    def render(self) -> str:
        return f"{self.name}: {len(self.quests)} quests, {len(self.dialogue)} lines"
