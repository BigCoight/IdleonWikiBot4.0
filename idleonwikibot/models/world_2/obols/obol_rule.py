"""What combining or fragmenting one obol does."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ObolRule(Model):
    """One obol's combining odds and costs, and the fragments it breaks into.

    All of it follows from the obol's ``ID`` (its tier) and ``sellPrice``
    through the game's rules (:mod:`facts.world_2.obols.obol_rules`).
    """

    item: str
    #: The obol's ``ID`` item field.
    tier: Count
    #: The chance two obols combine into the next tier.
    combine_chance: Numeric
    #: The chance a failed combine loses the obols; 0 where the draw cannot hit.
    loss_chance: Numeric
    #: Fragments and coins, per obol combined.
    fragment_cost: Count
    coin_cost: Numeric
    fragments: Count
    #: With achievement 99 earned.
    fragments_with_achievement: Count

    def render(self) -> str:
        return f"{self.item}: {self.combine_chance:.3g}, {self.fragments} fragments"
