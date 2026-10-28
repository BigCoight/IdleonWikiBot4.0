"""The Jewel Cog tiers, worked from the game's roll."""

from __future__ import annotations

from idleonwikibot.facts.world_3.construction.jewel_cog_roll import JEWEL_COG_ROLL
from idleonwikibot.models.world_3.construction.jewel_cog_tier import JewelCogTier
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: A Jewel Cog's id is this and its tier.
ITEM = "CogCry"


class JewelCogTierFacts(Repository[JewelCogTier]):
    """One row per tier, keyed by the tier from 0, from the ``jewel_cog_roll`` code fact."""
    place = Place("Construction")

    def build(self) -> None:
        fact = self.fact(JEWEL_COG_ROLL)
        if fact is None:
            return
        climbs, p = int(fact.climbs), float(fact.climb_chance)
        names = list(fact.names)
        if len(names) != climbs + 1:
            self.version.problem(f"{JEWEL_COG_ROLL.name}: {len(names)} names for {climbs + 1} tiers")
            return
        row = float(fact.row_chance)
        area = row + (1 - row) * float(fact.column_chance)
        for tier, name in enumerate(names):
            step = int(fact.boost_step) * tier
            self.add(str(tier), JewelCogTier(
                tier=tier, name=f"{name} Cog", item=f"{ITEM}{tier}",
                chance=p**tier * (1 - p) if tier < climbs else p**tier,
                chance_or_better=p**tier,
                boost_low=int(fact.boost_low) + step if tier else None,
                boost_high=int(fact.boost_high) + step if tier else None,
                area_chance=area if tier else None,
            ))
