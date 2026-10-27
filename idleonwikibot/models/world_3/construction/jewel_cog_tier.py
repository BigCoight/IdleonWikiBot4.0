"""One tier of Jewel Cog: how likely a new one is to reach it, and the boost it rolls."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class JewelCogTier(Model):
    """A Jewel Cog tier, from 0 (Topaz).

    A new cog climbs a tier at each draw under the climb chance, so it stops at
    tier ``k`` with ``chance`` and reaches it or better with ``chance_or_better``.
    Each climb rolls the cog's boost area again and, with one, a boost of
    ``boost_low`` to ``boost_high`` percent; the first tier is never climbed to
    and rolls none.
    """

    tier: Count
    name: str
    #: The game's cog id, ``CogCry<tier>``.
    item: str
    chance: Numeric
    chance_or_better: Numeric
    boost_low: Count | None
    boost_high: Count | None
    #: The chance the last climb gives the cog a boost area (a row or a column).
    area_chance: Numeric | None

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"{self.name} {self.chance:.4g}"
