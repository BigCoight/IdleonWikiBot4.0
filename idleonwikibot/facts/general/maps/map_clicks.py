"""What a player can click on each map, and the menu each click opens (`facts.shapes.scene_clicks`)."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.scene_clicks import Clicks
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class MapClicksRecord(Model):
    """The ``map_clicks`` record.

    ``regions``: per scene, each region its code binds a click to, as ``[region, handler, menu,
    menu2]``. ``actors``: per actor type, each picture its click handler tests, as ``[menu,
    menu2]``. ``menu`` and ``menu2`` are what the click sets ``MenuType`` and ``MenuType2`` to,
    ``None`` where it sets neither.
    """

    regions: dict[str, list[list[int | float | str | None]]]
    actors: dict[str, dict[str, list[int | float | None]]]


MAP_CLICKS = Fact(
    name="map_clicks",
    at=WHOLE_FILE,
    about="every region a map's code binds a click to, every picture an actor type's click tests, and the menu each opens",
    read=Clicks(),
    gives=MapClicksRecord,
    place=Place("Maps"),
)
