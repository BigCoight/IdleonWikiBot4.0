"""A map the Royal Guardian can build an outpost on, and the kills that clear it."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, Numeric


class RoyalOutpost(Model):
    """One outpost map, from ``RoyalG("HasOutpost")`` and ``RoyalG("OutpostKillsReq")``.

    A map's monsters are cleared, by kills, before an outpost is built on it.
    :attr:`kills` is the count the game asks before any bonus to kills counted.
    """

    #: The map's index, which every map table joins on.
    map_id: Count
    #: The map's internal name, as `MapRepo` keys it.
    map: str
    kills: Numeric

    class Meta:
        match_on = "map_id"

    def render(self) -> str:
        return f"{self.map}: {self.kills}"
