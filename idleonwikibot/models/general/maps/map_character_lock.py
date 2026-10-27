"""A map whose way on waits for more than one character."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class MapCharacterLock(Model):
    """A map's lock on its first exit: ``CustomMaps.MapMulticharReq``.

    The exit opens once ``characters`` of the player's characters have each
    cleared the map's kill requirement (``RegionLockMulticharProg`` counts the
    characters whose ``KillsLeft2Advance[map][0]`` is spent).
    """

    map_index: Count
    characters: Count

    class Meta:
        match_on = "map_index"
        hide = ("map_index",)

    def render(self) -> str:
        return f"Map {self.map_index}: {self.characters} characters"
