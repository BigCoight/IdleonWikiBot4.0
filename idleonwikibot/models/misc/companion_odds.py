"""The chance a companion pull lands in each rarity band."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class CompanionOdds(Model):
    """One food tier's cumulative band thresholds.

    A pull rolls once and stops at the first threshold it is under, so these
    rise. The band it stops in is then picked uniformly, which is why a
    companion's own chance depends on how many companions share its band and
    not on which companion it is.

    The last band carries no threshold: it is whatever is left, and writing
    ``1.0`` for it would state a number the game does not.
    """

    #: Which food tier, worst first. The game's own order.
    tier: Count
    #: The cumulative chance of stopping in each band but the last.
    thresholds: list[float] = []

    class Meta:
        match_on = "tier"

    def share(self, band: int) -> float:
        """The chance of landing in one band, before it is split between its members."""
        edges = [0.0, *self.thresholds, 1.0]
        return edges[band + 1] - edges[band]

    def render(self) -> str:
        return str(self.tier)
