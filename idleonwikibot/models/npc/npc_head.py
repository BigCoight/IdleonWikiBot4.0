"""What is known about an NPC besides what it says."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Numeric


class NpcHead(Model):
    """An NPC's world, where it stands, and the running joke.

    Only ``world`` is in the game's data, worked out from the seven `RANDOlist`
    entries that group NPCs by world. Everything else comes from
    `overrides/npc_heads.toml`: `location` and `kind` from the wiki, and the
    three joke fields from 3.0's published table, which is the only record of
    them -- they were rolled once with an unseeded generator and cannot be
    reproduced from its code (decision 72).

    An NPC with no entry gets the three joke fields rolled from the same lists,
    seeded on its own name so the answer is stable (decision 4).
    """

    #: The world the NPC belongs to, or empty where no list names it.
    world: str = ""
    #: The map the NPC stands on. From the wiki; empty where it does not say.
    location: str = ""
    #: `Secret`, `Event`, `PC`. Empty for an ordinary NPC.
    kind: str = ""

    birth_weight: Numeric = 0
    star_sign: str = ""
    mothers_maiden_name: str = ""

    #: Whether the three joke fields were rolled here rather than lifted from
    #: 3.0's table. Recorded so a value the wiki already shows is never mistaken
    #: for one this project invented.
    rolled: bool = False

    class Meta:
        match_on = "world"

    def render(self) -> str:
        return self.location or self.world or "Unknown"
