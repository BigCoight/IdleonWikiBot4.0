"""The maps whose first exit waits for more than one character."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import FiguresByKey, whole_of
from idleonwikibot.models.general.maps.map_character_lock import MapCharacterLock
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class MapCharacterLockRepo(Repository[MapCharacterLock]):
    """One row per locked map, keyed by the map index: ``MapMulticharReq``, a map
    index to the number of characters that must each clear the map before its
    first exit (portal 0) opens."""

    requirements = Section(FiguresByKey, "MapMulticharReq", one=True)
    place = Place("Maps", plumbing=True)

    def build(self) -> None:
        for key, characters in self.requirements.values.items():
            self.add(str(int(key)), MapCharacterLock(map_index=int(key), characters=whole_of(characters)))
