"""Sailing chest tiers, from the game's own threshold chain."""

from __future__ import annotations

from idleonwikibot.facts.world_5.sailing.sailing_chest_tiers import SAILING_CHEST_TIERS
from idleonwikibot.models.world_5.sailing.sailing_chest_tier import SailingChestTier
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class SailingChestTierFacts(Repository[SailingChestTier]):
    """``_customblocks.sailing_chest_tiers``, one row per tier, keyed by the tier.

    A tier's base chance is the width of its band of the draw: its threshold
    less the rarer tier's, and ``1`` less the last threshold for the tier every
    other draw gets.
    """
    place = Place("Sailing")

    def build(self) -> None:
        found = self.fact(SAILING_CHEST_TIERS)
        if found is None:
            return
        floor = 0.0
        for step in found.tiers:
            below = step.below
            top = 1.0 if below is None else float(below)
            try:
                row = SailingChestTier(tier=step.value, below=below, base_chance=top - floor)
            except ValueError as error:
                self.version.problem(f"{SAILING_CHEST_TIERS.name} {step}: {error}")
                continue
            floor = top
            self.add(str(row.tier), row)
