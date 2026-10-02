"""How a new Tiny Cog's tier and kind are rolled, from the game's code."""

from __future__ import annotations

from idleonwikibot.models.world3.tiny_cog_roll import TinyCogRoll
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "tiny_cog_roll"

#: The one row.
ONLY = "tiny_cogs"


class TinyCogRollRepo(Repository[TinyCogRoll]):
    """One row, ``tiny_cogs``, from the ``tiny_cog_roll`` code fact."""

    sections = (FACTS,)
    category = "Worlds/3"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is None:
            return
        self.add(ONLY, TinyCogRoll(
            start_cap=fact["startCap"], grid_bonus=fact["startBonuses"]["grid"], jelly_bonus=fact["startBonuses"]["jelly"],
            climbs=fact["climbs"], climb_chance=fact["climbChance"], kinds=fact["kinds"], tier_cap=fact["tierCap"],
        ))
