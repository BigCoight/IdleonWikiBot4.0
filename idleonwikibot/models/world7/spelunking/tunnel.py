"""One spelunking tunnel."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class SpelunkingTunnel(Model):
    """A tunnel: its name, its boss depth, and what finishing it unlocks.

    Three entries of `Spelunky` describe the tunnels between them, none read by
    any logic rule. All three are named in `overrides/names/section_indexes/` on
    the strength of their contents -- 15 place names, 15 ascending depths, 15
    unlock sentences, in step.
    """

    index: Count
    name: DisplayText
    #: The depth at which the tunnel's boss appears.
    boss_depth: Count
    lore_bonus: DisplayText = ""
    #: The rocks this tunnel turns up, by name, from `DiscoveryRepo`.
    discoveries: list[str] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} (boss at {self.boss_depth})"
