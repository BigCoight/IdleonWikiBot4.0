"""MapStation."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class MapStation(Model):
    """One thing a player clicks on a map, and the menu it opens.

    A **region** station is the placed actor a map's clickable region covers, its ``handler`` the
    region's (``_event_Anvil``); an **actor** station is a picture its actor type's click handler
    tests, ``handler`` none. ``menu`` and ``menu2`` are what the click sets ``MenuType`` and
    ``MenuType2`` to, none where it sets neither. A station is an **NPC's** where the map places it
    as an NPC, its picture is an NPC's, or its click region covers an NPC.
    """

    #: The station's key in `MapStationRepo` (``map:instance``, ``map:picture``).
    key: str = ""
    map: Count
    #: The map's name (``Outer World Town``).
    area: DisplayText = ""
    #: The placed actor's instance on the map; none for a picture the map's code makes.
    instance: Count | None = None
    picture: str
    #: The actor type, as the resource table names it (``Scenery``, ``NPCs``).
    actor_type: str = ""
    handler: str | None = None
    menu: Numeric | None = None
    menu2: Numeric | None = None
    #: The station's name from the game: its click handler's as words (``_event_HatRack`` ``Hat Rack``),
    #: else its picture's. The game holds no display name for a station.
    name: str = ""
    #: The NPC whose station it is (its picture, the NPC's internal name); none for a station of its own.
    npc: str | None = None

    class Meta:
        hide = ("key",)

    def render(self) -> str:
        opened = f" opens {self.menu}/{self.menu2}" if self.menu is not None or self.menu2 is not None else ""
        return f"map {self.map}: {self.picture} ({self.handler or 'clicked'}){opened}"
