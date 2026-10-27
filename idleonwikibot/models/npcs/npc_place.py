"""Where an NPC stands, worked out rather than declared."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model


class PlacementEvidence(StrEnum):
    """What put an NPC on a map.

    Recorded per placement, because the two are different claims about
    different things and their agreeing is not the same as their being one
    fact. :attr:`Actor` says a figure of this NPC stands on the map.
    :attr:`Main` says a shipped table names this NPC at the map's position --
    and **that table is not a census of NPCs**: 20 of its 99 values are monster
    ids, `Nothing`, or the game's padding, so a placement of this kind vouches
    for the map being about the NPC and not for anything standing anywhere.

    Blending them under one word would present a decompiled `setAnimation` call
    and a positional table lookup as the same evidence, which is exactly what a
    reader must be able to tell apart.
    """

    #: An NPC actor stands on the map, and the map's own compiled behaviour
    #: names it as this NPC.
    Actor = "actor"
    #: The map's row in the main-NPC table names this NPC, and no actor of the
    #: map's own carries the name.
    Main = "main"
    #: Both say so.
    Both = "both"


class NpcPlace(Model):
    """One map an NPC is placed in, and what says so.

    Both names are kept. They disagree in ways that matter -- five NPCs spell
    their declared location differently from the map they stand in -- and four
    map files ship with no row in the name table at all, so :attr:`name` is
    sometimes genuinely absent rather than unresolved. Keeping only the display
    name loses those placements; keeping only the internal one makes every row
    a lookup.
    """

    #: The map's own name, matching `MapLayout.name` and `MapName.internal_name`.
    internal_name: str
    #: What the game shows the map as. Empty where the name table has no row for
    #: this map, which is not a failure to paper over: the file ships and the
    #: table does not mention it.
    name: str = ""
    evidence: PlacementEvidence

    class Meta:
        match_on = "internal_name"
        hide = ("internal_name",)

    def render(self) -> str:
        return f"{self.name or self.internal_name} ({self.evidence.value})"
