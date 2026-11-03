"""MapStation."""

from __future__ import annotations

from idleonwikibot.core.text import words
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric

#: What a click handler's name begins with, left out of the station's name.
HANDLER_PREFIX = "_event_"


class MapStation(Model):
    """One thing a player clicks on a map, and the menu it opens.

    A **region** station is the placed actor a map's clickable region covers, its ``handler`` the
    region's (``_event_Anvil``); an **actor** station is a picture its actor type's click handler
    tests, ``handler`` none. ``menu`` and ``menu2`` are what the click sets ``MenuType`` and
    ``MenuType2`` to, none where it sets neither. A station is an **NPC's** where the map places it
    as an NPC or its picture is an NPC's.
    """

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
    npc: bool = False

    @property
    def click_name(self) -> str:
        """The station's name from the game: its click handler's as words (``_event_HatRack``
        ``Hat Rack``), else its picture's."""
        return words(self.handler.removeprefix(HANDLER_PREFIX) if self.handler else self.picture)

    def render(self) -> str:
        opened = f" opens {self.menu}/{self.menu2}" if self.menu is not None or self.menu2 is not None else ""
        return f"map {self.map}: {self.picture} ({self.handler or 'clicked'}){opened}"
