"""The Research level each Minehead upgrade needs, from the game's code."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Numeric


class MineheadRules(Model):
    """Constants of ``_customBlock_Minehead("UpgLvREQ")`` (``core.extract.minehead_rules``).

    Upgrade ``t`` needs Research level
    ``base + step * t + floor(t / every) + floor(t / every_2)``.
    """

    base: Numeric
    step: Numeric
    every: Numeric
    every_2: Numeric

    def research_level(self, position: int) -> float:
        """The Research level upgrade ``position`` needs."""
        return self.base + self.step * position + position // self.every + position // self.every_2

    def render(self) -> str:
        return f"Minehead upgrades from Research level {self.base}"
