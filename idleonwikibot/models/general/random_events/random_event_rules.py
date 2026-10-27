"""Random events' loose constants: the maps they happen on."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class RandomEventRules(Model):
    """Random events' loose constants: the maps they happen on.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: `RandomEvent("MapOfEvent")` draws from these, World 1.
    world1_maps: list[str]
    #: The same, World 2.
    world2_maps: list[str]
    #: The same, World 3.
    world3_maps: list[str]
    #: The same, World 4, read as `RANDOlist[68 + 3]`.
    world4_maps: list[str]
    #: The same, World 5.
    world5_maps: list[str]
    #: The same, World 6.
    world6_maps: list[str]

    def render(self) -> str:
        return "RandomEventRules"
