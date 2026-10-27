"""The stationary unit an outpost's Command Rank adds, rank by rank."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class OutpostCommandRank(Model):
    """One Command Rank and the unit reaching it adds.

    From ``RoyalG("PassiveUnitsz")``, which counts each unit type an outpost
    holds at its rank, and the Royal Armory panel's text naming the types in
    order. Reaching a rank adds the one type whose count rises; the order
    repeats every :attr:`cycle` ranks. A glorified outpost holds one
    :attr:`glorified_adds` more, whatever its rank. :attr:`upgrade`, :attr:`cycle`
    and :attr:`glorified_adds` are the same on every row.
    """

    #: The row of the Royal Armory upgrade whose panel names the units: the one
    #: boosting each Command Rank (an outpost's own rank, not the upgrade's level).
    upgrade: Count
    rank: Count
    #: The unit reaching this rank adds.
    adds: str
    #: How many ranks the order takes to repeat.
    cycle: Count
    glorified_adds: str

    class Meta:
        match_on = "rank"

    def render(self) -> str:
        return f"rank {self.rank}: {self.adds}"
