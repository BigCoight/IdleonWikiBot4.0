"""One spelunking tunnel."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class SpelunkingTunnel(Model):
    """A tunnel: its name, its boss depth, and what finishing it unlocks.

    Three entries of `Spelunky` describe the tunnels between them, none read by
    any logic rule. All three are named in `overrides/names/section_indexes/` on
    the strength of their contents -- 15 place names, 15 ascending depths, 15
    unlock sentences, in step.
    """

    index: Count
    name: DisplayText
    #: The depth at which the tunnel's boss appears, **counted as the game
    #: counts it to a player**. The stored column is one less, and the game adds
    #: the one back when it says so out loud:
    #: ``"Lore_Boss_found_at_Depth_" + Math.round(Spelunky[7][tunnel] + 1)``.
    #: The raw value is the internal depth index, which the game compares
    #: against its own counter; publishing that under a heading reading *Depth*
    #: would be off by one from everything a player is told.
    boss_depth: Count
    lore_bonus: DisplayText = ""
    #: The rocks this tunnel turns up, by name, from `SpelunkingDiscoveryRepo`.
    discoveries: list[str] = []

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.name} (boss at {self.boss_depth})"
