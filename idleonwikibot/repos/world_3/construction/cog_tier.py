"""CogTier: each cog tier with its boost roll and its basic roll."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_3.construction.boost_cog_tier import BoostCogTier
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_3.construction.basic_cog_repo import BasicCogTierRepo
from idleonwikibot.repos.world_3.construction.boost_cog_tier_repo import BoostCogTierRepo


class CogTierRow(BoostCogTier):
    """A BoostCogTier row joined with BasicCogTierRepo."""

    from_level: Count | None = None
    most: Count | None = None


class CogTier(Combined[CogTierRow]):
    """Each cog tier, keyed from 0: the boost roll's chance and stats, the basic roll's levels."""

    row = CogTierRow

    primary = BoostCogTierRepo
    joins = (Join(BasicCogTierRepo, drop=("tier", "name")),)
