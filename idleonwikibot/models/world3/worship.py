"""One worship totem."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, Numeric


class WorshipTotem(Model):
    """A totem: the monster it summons, and the numbers around it.

    Seven of the nine columns have no name anybody has worked out. Column 2 is
    plainly a monster -- its values are registration keys the monster table
    holds -- and the map comes from `WorshipMapType`, which says which map each
    totem is on. The rest are asked about.
    """

    index: Count
    #: The map this totem stands on, from `WorshipMapType`.
    map_index: Count = 0

    x1: Numeric = at(0)
    x2: Numeric = at(1)
    monster: str = at(2)
    x3: Numeric = at(3)
    x4: Numeric = at(4)
    x5: Numeric = at(5)
    x6: Numeric = at(6)
    x7: Numeric = at(7)
    x8: Numeric = at(8)

    class Meta:
        width = 9
        match_on = "index"

    def render(self) -> str:
        return f"Totem {self.index}: {self.monster}"
