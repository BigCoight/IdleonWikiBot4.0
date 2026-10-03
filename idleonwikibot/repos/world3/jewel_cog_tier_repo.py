"""The Jewel Cog tiers, worked from the game's roll."""

from __future__ import annotations

from idleonwikibot.models.world3.jewel_cog_tier import JewelCogTier
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "jewel_cog_roll"

#: A Jewel Cog's id is this and its tier.
ITEM = "CogCry"


class JewelCogTierRepo(Repository[JewelCogTier]):
    """One row per tier, keyed by the tier from 0, from the ``jewel_cog_roll`` code fact."""

    sections = (FACTS,)
    category = "Worlds/3"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is None:
            return
        climbs, p = int(fact["climbs"]), float(fact["climbChance"])
        names = list(fact["names"])
        if len(names) != climbs + 1:
            self.version.problem(f"{FACT}: {len(names)} names for {climbs + 1} tiers")
            return
        row = float(fact["rowChance"])
        area = row + (1 - row) * float(fact["columnChance"])
        for tier, name in enumerate(names):
            step = int(fact["boostStep"]) * tier
            self.add(str(tier), JewelCogTier(
                tier=tier, name=f"{name} Cog", item=f"{ITEM}{tier}",
                chance=p**tier * (1 - p) if tier < climbs else p**tier,
                chance_or_better=p**tier,
                boost_low=int(fact["boostLow"]) + step if tier else None,
                boost_high=int(fact["boostHigh"]) + step if tier else None,
                area_chance=area if tier else None,
            ))
