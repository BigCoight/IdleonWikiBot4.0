"""What each offering costs after a number of divines pleased."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class DivinityOfferingCost(Model):
    """The cost of an offering at each odds tier, after ``divines_pleased`` divines.

    ``odds`` and ``costs`` run over the offering tiers in the game's order,
    ``Divinity("OfferingOdds")`` from its first arm to its last.
    """

    #: ``Divinity[25]``, the divines pleased so far.
    divines_pleased: Count
    #: The chance each offering tier gives, as the game writes it (``.01`` is 1%).
    odds: list[Numeric] = []
    #: What each tier costs; ``Divinity("OfferingCost")``, which rounds up
    #: below a million.
    costs: list[Numeric] = []

    class Meta:
        match_on = "divines_pleased"

    def render(self) -> str:
        return f"{self.divines_pleased}: " + ", ".join(f"{one:g}" for one in self.costs)
