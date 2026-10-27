"""CogTier: each cog tier with its boost roll and its basic roll."""

from __future__ import annotations

from idleonwikibot.models.world3.boost_cog_tier import BoostCogTier
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world3.basic_cog_repo import BasicCogTierRepo
from idleonwikibot.repos.world3.boost_cog_tier_repo import BoostCogTierRepo


class CogTier(Combined[BoostCogTier]):
    """Each cog tier, keyed from 0: the boost roll's chance and stats, the basic roll's levels."""

    primary = BoostCogTierRepo
    joins = (Join(BasicCogTierRepo, drop=("tier", "name")),)
