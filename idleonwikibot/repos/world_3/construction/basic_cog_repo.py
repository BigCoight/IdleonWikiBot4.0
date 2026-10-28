"""The basic cogs' tiers and bodies, from the cog reward handler's code."""

from __future__ import annotations

from idleonwikibot.facts.world_3.construction.basic_cog_roll import BASIC_COG_ROLL
from idleonwikibot.models.world_3.construction.basic_cog import BasicCogBody, BasicCogTier
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.construction.boost_cog_tier_repo import BoostCogTierRepo


class BasicCogTierRepo(Repository[BasicCogTier]):
    """``_customblocks.basic_cog_roll``'s tiers, keyed by tier from 0, named as `BoostCogTierRepo` names them."""
    place = Place("Construction")

    names: BoostCogTierRepo

    def build(self) -> None:
        found = self.fact(BASIC_COG_ROLL)
        if found is None:
            return
        names = [one.name for one in self.names.as_list]
        for key, most in sorted(found.most.items()):
            tier = int(key)
            self.add(key, BasicCogTier(tier=tier, name=names[tier] if tier < len(names) else key,
                                       from_level=found.from_level.get(key), most=most))


class BasicCogBodyFacts(Repository[BasicCogBody]):
    """``_customblocks.basic_cog_roll``'s bodies, keyed by code: the broken one first, then one stat, then more.

    The broken body shares its name with ``A0``: the cog naming reads the
    code's fifth and sixth characters, which are ``A0`` in both.
    """
    place = Place("Construction")

    def build(self) -> None:
        found = self.fact(BASIC_COG_ROLL)
        if found is None:
            return
        bodies = found.bodies
        broken = found.broken
        self.add(broken, BasicCogBody(code=broken, name=bodies[broken[:2]]))
        for code in sorted(bodies):
            self.add(code, BasicCogBody(code=code, name=bodies[code], rank=int(code[1:])))
