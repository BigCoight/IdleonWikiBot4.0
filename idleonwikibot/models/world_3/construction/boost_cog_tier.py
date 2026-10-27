"""One cog tier's boost roll: how likely a collected cog is boosted, and how."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class BoostCogStat(Model):
    """A stat a boost can raise: its ``CogMapKeys`` letter and label, its chance given a boost, and its range."""

    letter: str
    label: str
    chance: Numeric
    low: Count
    high: Count


class BoostCogArea(Model):
    """An area a boost can cover: the game's word for it, the cog's name for it, and its chance given a boost."""

    area: str
    name: str
    chance: Numeric


class BoostCogTier(Model):
    """A cog tier (from 0, Nooby) and its boost: the chance of one, each area's chance and each stat's, given one."""

    tier: Count
    name: str
    boost_chance: Numeric
    areas: list[BoostCogArea]
    stats: list[BoostCogStat]

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"{self.name} {self.boost_chance:g}"
