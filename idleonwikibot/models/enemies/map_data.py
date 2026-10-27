"""Which monster lives on a map."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ShippedName
from idleonwikibot.models.general.maps.map_name import MapName


class MapData(Model):
    """One map, the monster on it, and what it takes to get in.

    ``MapAFKtarget`` names the monster a character left on the map fights, which
    is the map's monster. The world is the map's index divided by the 50 slots
    the game reserves per world -- verified at all seven boundaries -- and the
    portal requirements come from ``MapDetails`` at the same index.

    The whole map is embedded rather than referred to by id: a consumer asking
    what an enemy's area is called should not have to hold a second table to
    find out.
    """

    enemy: str
    world: str
    map: MapName
    portal_requirements: list[Count] = []

    #: The monster's shipped name -- `mushG` is `Green Mushroom`.
    display_name: ShippedName = None

    class Meta:
        match_on = "enemy"

    def render(self) -> str:
        return f"{self.enemy} on {self.map.name}"
