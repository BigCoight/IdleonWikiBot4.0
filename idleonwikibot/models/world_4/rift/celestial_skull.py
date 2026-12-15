"""A Celestial Skull: the Deathnote monster it is claimed on, and what its five tasks ask."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models._core.types import Count, ShippedName


class CelestialSkull(Model):
    """The skull claimed after ``claimed`` others: the Rift's skull screen names its monster by
    walking the Deathnote's monsters in order (``Stuff2("Celestial_TargetName")``) to the one at
    ``claimed``; ``number`` counts from 1."""

    number: Count
    claimed: Count
    monster: str
    name: ShippedName = None

    def render(self) -> str:
        return f"skull {self.number}: {self.monster}"


class CelestialSkullTasks(CelestialSkull):
    """A skull with its tasks' numbers: the Deathnote kills, the Crystal Skulls to find, and one
    in how many a Crystal Skull drops at no Drop Rarity bonus."""

    kills: float | None = None
    crystal_skulls: float | None = None
    drop_odds: float | None = None


class CelestialSkullFormulas(Model):
    """The skull rules, each written in the skulls claimed so far (the page's ``skullsClaimed``)."""

    kills: RuleFormula
    crystal_skulls: RuleFormula
    drop_odds: RuleFormula
    #: The stat a kill's Crystal Skull roll multiplies its chance by (``crystal_skull_roll``).
    rolled_by: str | None = None
