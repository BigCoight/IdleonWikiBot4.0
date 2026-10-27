"""A map the Royal Guardian can build an outpost on, and the kills that clear it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class RoyalOutpost(Model):
    """One outpost map, from ``RoyalG("HasOutpost")`` and ``RoyalG("OutpostKillsReq")``.

    A map's monsters are cleared, by kills, before an outpost is built on it.
    :attr:`kills` is the count the game asks before any bonus to kills counted.
    **A map is only reachable once the kingdom reaches its world**: World 1,
    and one more per Kingdom Expansion bought (``RoyalG("MapWorldsUnlocked")``).
    An expansion on no shelf of the Royal Armory cannot be bought, so
    :attr:`world_reached` is false for a world whose expansion is on none.
    """

    #: The map's index, which every map table joins on.
    map_id: Count
    #: The map's internal name, as `MapRepo` keys it.
    map: str
    kills: Numeric
    #: The map's world, from 0.
    world: Count
    world_reached: bool

    class Meta:
        match_on = "map_id"
        hide = ("map_id",)

    def render(self) -> str:
        return f"{self.map}: {self.kills}"
