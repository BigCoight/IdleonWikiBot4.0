"""How often one launched Arcade ball wins one reward."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class ArcadeOdds(Model):
    """A reward's expected count per ball launched, the balls it releases included.

    A portal drops a ball at its gate and the jackpot drops a run of them;
    each is counted where it lands, so the figure is what one launch yields on
    average, not the chance one landing gives. A reward that hands out one of
    several items has one row per item, its share applied.
    """

    #: The reward's id (``a9``), as `ArcadeReward` writes it.
    reward: str
    #: The item, for a reward that hands out items; None otherwise.
    item: str | None = None
    per_launch: Numeric

    class Meta:
        match_on = "reward"

    def render(self) -> str:
        return f"{self.reward} {self.item or ''}: {self.per_launch:.6g}"
