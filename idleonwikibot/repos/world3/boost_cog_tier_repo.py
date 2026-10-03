"""Each cog tier's boost roll, from the game's code, with the stats named by ``CogMapKeys``."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world3.boost_cog_tier import (
    BoostCogArea,
    BoostCogStat,
    BoostCogTier,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "boost_cog_roll"
KEYS = "CogMapKeys"


class BoostCogTierRepo(Repository[BoostCogTier]):
    """One row per cog tier, keyed by the tier from 0, from the ``boost_cog_roll`` code fact."""

    sections = (FACTS, KEYS)
    category = "Worlds/3"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is None:
            return
        keys: Any = self.section(KEYS)
        for tier, one in enumerate(fact["tiers"]):
            stats = [
                BoostCogStat(letter=letter, label=str(keys.get(letter, letter)).replace("_", " ").strip(),
                             chance=chance, low=one["ranges"][letter][0], high=one["ranges"][letter][1])
                for letter, chance in one["stats"].items()
            ]
            areas = [
                BoostCogArea(area=area, name=str(fact["areaNames"].get(area, area)), chance=chance)
                for area, chance in one["areas"].items()
            ]
            self.add(str(tier), BoostCogTier(tier=tier, name=str(one["name"]), boost_chance=one["boostChance"],
                                             areas=areas, stats=stats))
