"""A station's and a portal's picture on the Worlds tables: the wiki file holding the game's sprite for it.

The picture index (``wiki-pictures``, ``row_pictures.toml``'s ``MapStationRepo`` and ``PortalAnimationRepo``
rules) finds the wiki file whose bytes are the station's scenery animation or the portal's animation,
else the file its name gives; a row the wiki holds neither for is listed for an upload under its
rule's name and carries no ``file``.
"""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.rule_price import RulePick
from idleonwikibot.models.general.maps.map_station import MapStation
from idleonwikibot.views.picture_index import PictureIndex


class StationPicture(Shown[MapStation]):
    """A station's wiki picture, where the wiki holds one."""

    file: str = ""

    @classmethod
    def of(cls, one: MapStation, source: Source, **given: object) -> Self:
        return super().of(one, source, file=PictureIndex.for_version(source.version).of("MapStationRepo", one.key).file)


class PortalPicture(Shown[RulePick]):
    """A portal's wiki picture, where the wiki holds one; the row names its exit (``map:exit``)."""

    file: str = ""

    @classmethod
    def of(cls, one: RulePick, source: Source, **given: object) -> Self:
        return super().of(one, source, file=PictureIndex.for_version(source.version).of("PortalAnimationRepo", one.row).file)
