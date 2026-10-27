"""The Caverns' loose constants: villagers, cavern titles and the Motherlode's kinds."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText


class HoleRules(Model):
    """The Caverns' loose constants: villagers, cavern titles and the Motherlode's kinds.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: What each villager does, as their screen says it.
    villager_descriptions: list[DisplayText]
    #: Each cavern's title.
    cavern_titles: list[DisplayText]
    #: The efficiency each Motherlode kind counts (`MotherlodeEffBase`).
    motherlode_efficiencies: list[DisplayText]
    #: The item each Motherlode kind drops.
    motherlode_drops: list[str]
    #: What each Motherlode kind calls a layer.
    motherlode_layers: list[DisplayText]

    def render(self) -> str:
        return "HoleRules"
