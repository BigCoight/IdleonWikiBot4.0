"""What a player can click on each map, and the menu each click opens (`facts.shapes.scene_clicks`)."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.scene_clicks import Clicks
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.repos._core.places import Place


class MapClick(Model):
    """The menu a click opens: what it sets ``MenuType`` and ``MenuType2`` to, none where it sets neither."""

    menu: Numeric | None = None
    menu2: Numeric | None = None

    @property
    def opens_a_menu(self) -> bool:
        return self.menu is not None or self.menu2 is not None


class MapRegionClick(MapClick):
    """A region a map's code binds a click to, and the handler it runs."""

    region: Count
    handler: str


class MapClicksRecord(Model):
    """The ``map_clicks`` record: per scene, each region its code binds a click to; per actor type,
    each picture its click handlers test."""

    regions: dict[str, list[MapRegionClick]]
    actors: dict[str, dict[str, MapClick]]


MAP_CLICKS = Fact(
    name="map_clicks",
    at=WHOLE_FILE,
    about="every region a map's code binds a click to, every picture an actor type's click tests, and the menu each opens",
    read=Clicks(),
    gives=MapClicksRecord,
    place=Place("Maps"),
)
