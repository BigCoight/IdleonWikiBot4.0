"""One sailing island."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText


class IslandInfo(Model):
    """An island, its distance, and what it holds.

    The name is not in `IslandInfo` at all: **all 17 rows carry the same first
    column, the literal `Sahara`**, so that column is not read -- it identifies
    nothing and repeating it on every row would look like data. The names come
    from `overrides/sailing_islands.toml`, where 3.0 held them as a list in code.

    ``artifacts`` is read from the parallel `IslandInfobox` section at the same
    position, which is the only place the count appears.
    """

    name: str
    distance: Count = at(1)
    relic_1: Count = at(2)
    relic_2: Count = at(3)
    relic_3: Count = at(4)
    unlock_quantity: Count = at(5)
    #: A string, deliberately. 3.0 called it `cloudsUnlocked` and typed it
    #: numeric, but two of the 17 rows read `4.6.3` and `9.11`, which are not
    #: numbers -- 3.0's own numeric type swallowed them as -1. What they are is
    #: on the developer question list.
    x1: DisplayText = at(6)
    #: An `x,y` pair the interface points at, as one string.
    position: DisplayText = at(7)
    exp_per_trip: Count = at(8)

    #: How many artifacts the island can turn up, from `IslandInfobox`.
    artifacts: Count = 0

    class Meta:
        width = 9
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} ({self.distance})"
