"""A station's picture on the Worlds tables: the wiki file holding the game's sprite for it.

The picture index (``wiki-pictures``, ``row_pictures.toml``'s ``MapStationRepo`` rule) finds the wiki
file whose bytes are the station's scenery animation, else the file its name gives; a station the
wiki holds neither for is listed for an upload under ``<name>.gif`` and carries no ``file``.
"""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.picture_index import PictureIndex
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.general.maps.map_station import MapStation


class StationPicture(Shown[MapStation]):
    """A station's wiki picture, where the wiki holds one."""

    file: str = ""

    @classmethod
    def of(cls, one: MapStation, source: Source) -> Self:
        return cls(file=PictureIndex.for_version(source.version).of("MapStationRepo", one.key).file)
