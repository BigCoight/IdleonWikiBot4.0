"""Each cog tier's boost roll, from the game's code, with the stats named by ``CogMapKeys``."""

from __future__ import annotations

from idleonwikibot.facts.world_3.construction.boost_cog_roll import BOOST_COG_ROLL
from idleonwikibot.models._core.plain_values import GameTextsByKey
from idleonwikibot.models.world_3.construction.boost_cog_tier import (
    BoostCogArea,
    BoostCogStat,
    BoostCogTier,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

KEYS = "CogMapKeys"


class BoostCogTierRepo(Repository[BoostCogTier]):
    """One row per cog tier, keyed by the tier from 0, from the ``boost_cog_roll`` code fact."""

    labels = Section(GameTextsByKey, KEYS, one=True)
    place = Place("Construction")

    def build(self) -> None:
        fact = self.fact(BOOST_COG_ROLL)
        if fact is None:
            return
        keys = self.labels.values
        for tier, one in enumerate(fact.tiers):
            stats = [
                BoostCogStat(letter=letter, label=str(keys.get(letter, letter)),
                             chance=chance, low=one.ranges[letter][0], high=one.ranges[letter][1])
                for letter, chance in one.stats.items()
            ]
            areas = [
                BoostCogArea(area=area, name=str(fact.area_names.get(area, area)), chance=chance)
                for area, chance in one.areas.items()
            ]
            self.add(str(tier), BoostCogTier(tier=tier, name=str(one.name), boost_chance=one.boost_chance,
                                             areas=areas, stats=stats))
