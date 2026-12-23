"""What the Celestial Skulls give, a row for each bonus."""

from __future__ import annotations

from idleonwikibot.facts.world_4.rift.celestial_skull_bonuses import (
    CELESTIAL_SKULL_BONUS_RULES,
    CELESTIAL_SKULL_BONUSES,
    MULTIKILL,
    MULTIKILL_TIER_RULES,
    MULTIPLIER,
)
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models.world_4.rift.celestial_skull import CelestialSkullBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The most Multikill damage tiers' row, beside the multipliers' by their numbers.
TIERS = "multikill"


class CelestialSkullBonusRepo(Repository[CelestialSkullBonus]):
    """The multipliers in the game's order, then the most Multikill damage tiers. None on a build without them."""

    place = Place("Rift")

    def build(self) -> None:
        read = self.fact(CELESTIAL_SKULL_BONUSES)
        if read is None:
            return
        for one in read.multipliers:
            self.add(str(one.index), CelestialSkullBonus(
                bonus=str(one.index), starts_at=one.past + 1, per_skull=one.per, percent=True,
                formula=RuleFormula(fact=CELESTIAL_SKULL_BONUS_RULES.name, rule=MULTIPLIER, arguments=[one.index, 0])))
        self.add(TIERS, CelestialSkullBonus(
            bonus=TIERS, starts_at=1, per_skull=1, percent=False,
            formula=RuleFormula(fact=MULTIKILL_TIER_RULES.name, rule=MULTIKILL, arguments=[0])))
