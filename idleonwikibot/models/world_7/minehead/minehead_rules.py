"""The Research level each Minehead upgrade needs, from the game's code."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class MineheadRules(Model):
    """Constants of ``_customBlock_Minehead("UpgLvREQ")`` (``facts.world_7.minehead.minehead_rules``).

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

    #: Each floor's board, rows then columns: `Minehead("Tiles_RowCol")` splits
    #: `Research[9][floor]` on `,` (`TotalTiles` is their product).
    board_sizes: list[list[int]] = []

    def render(self) -> str:
        return f"Minehead upgrades from Research level {self.base}"
