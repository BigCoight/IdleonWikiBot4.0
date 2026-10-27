"""The maps whose first exit waits for more than one character."""

from __future__ import annotations

from idleonwikibot.models.general.maps.map_character_lock import MapCharacterLock
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class MapCharacterLockRepo(Repository[MapCharacterLock]):
    """One row per locked map, keyed by the map index: ``MapMulticharReq``, a map
    index to the number of characters that must each clear the map before its
    first exit (portal 0) opens."""

    sections = ("MapMulticharReq",)
    place = Place("Maps", plumbing=True)

    def build(self) -> None:
        for key, characters in self.section("MapMulticharReq").items():
            self.add(str(int(key)), MapCharacterLock(map_index=int(key), characters=characters))
