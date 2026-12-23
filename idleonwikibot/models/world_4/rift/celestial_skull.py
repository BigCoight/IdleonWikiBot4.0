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



class SkullMultiplier(Model):
    """One multiplier of the ``celestial_skull_bonuses`` record: ``per`` percent for each skull past ``past``."""

    index: int
    per: float = 1
    past: int = 0


class SkullMultikill(Model):
    """The most Multikill damage tiers with no skull claimed; each skull is one more."""

    base: int


class SkullBonusesRead(Model):
    """The ``celestial_skull_bonuses`` record."""

    multipliers: list[SkullMultiplier]
    multikill: SkullMultikill


class CelestialSkullBonus(Model):
    """One bonus the Celestial Skulls give, and how it grows: a multiplier by its number in the game's
    rule, or the most Multikill damage tiers (``multikill``)."""

    bonus: str
    #: The first skull that raises it.
    starts_at: Count
    #: What each skull from there on adds: percent of a multiplier, or tiers.
    per_skull: float
    percent: bool
    #: The bonus's rule, written in the skulls claimed.
    formula: RuleFormula

    def render(self) -> str:
        return f"{self.bonus}: +{self.per_skull:g} from skull {self.starts_at}"


class CelestialSkullFormulas(Model):
    """The skull rules, each written in the skulls claimed so far (the page's ``skullsClaimed``)."""

    kills: RuleFormula
    crystal_skulls: RuleFormula
    drop_odds: RuleFormula
    #: The stat a kill's Crystal Skull roll multiplies its chance by (``crystal_skull_roll``).
    rolled_by: str | None = None
    #: What the skulls claimed give, each by its own rule.
    bonuses: list[CelestialSkullBonus] = []
