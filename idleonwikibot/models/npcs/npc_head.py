"""What is known about an NPC besides what it says."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class NpcHead(Model):
    """An NPC's world, where it stands, and the running joke.

    Only ``world`` is in the game's data, worked out from the seven `RANDOlist`
    entries that group NPCs by world. ``location`` and ``kind`` come from
    `overrides/tables/npc_heads.toml` and are the wiki's, because the game says
    neither.

    **The three joke fields are the wiki's, not the game's.** Nothing in the
    bundle holds a star sign, a maiden name or a birth weight. The values the
    wiki's pages carry are recorded in `overrides/tables/npc_heads.toml`; an
    NPC with none recorded has them rolled from its own name.
    """

    #: The world the NPC belongs to, or empty where no list names it.
    world: str = ""
    #: The map the NPC stands on. From the wiki; empty where it does not say.
    location: str = ""
    #: `Secret`, `Event`, `PC`. Empty for an ordinary NPC.
    kind: str = ""

    #: The running joke: the wiki's value, or rolled from the NPC's name where
    #: the wiki has none. Not a fact about anything. The weight is in kg.
    birth_weight: Numeric = 0
    star_sign: str = ""
    mothers_maiden_name: str = ""

    class Meta:
        match_on = "world"

    def render(self) -> str:
        return self.location or self.world or "Unknown"
