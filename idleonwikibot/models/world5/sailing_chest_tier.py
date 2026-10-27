"""One tier a sailing chest can reach."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class SailingChestTier(Model):
    """A chest tier and the luck-divided draw it needs.

    ``_customBlock_AddChest`` divides a draw from ``[0, 1)`` by
    ``1 + (captain bonus 4 + artifact 9) / 200`` and gives the first tier whose
    threshold the result is under, rarest first.
    """

    tier: Count
    #: The draw must be under this; `None` for the tier every other draw gets.
    below: Numeric | None = None
    #: The chance of this tier and no rarer one, with no luck bonus.
    base_chance: Numeric

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"tier {self.tier}: {self.base_chance}"
