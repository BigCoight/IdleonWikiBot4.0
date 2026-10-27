"""One step of the obol altar's reroll chain."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class ObolRerollStep(Model):
    """A step the reroll tries, in order: the stat it sets and how.

    The step is taken when ``1 == randomInt(odds_low, odds_high)`` (always,
    where both are None) and the obol's type is not in ``skips`` and it has the
    misc text ``needs``; the stat is then set to ``randomInt(low, high)``.
    ``high`` is the code's expression, ``ID`` the obol's rarity from 0.
    """

    order: Count
    stat: str
    odds_low: int | None = None
    odds_high: int | None = None
    skips: list[str] = []
    needs: str = ""
    low: int
    high: str

    class Meta:
        match_on = "order"
        hide = ("order",)

    @property
    def chance(self) -> float:
        """The chance the step's draw comes up 1."""
        if self.odds_low is None or self.odds_high is None:
            return 1.0
        if not self.odds_low <= 1 <= self.odds_high:
            return 0.0
        return 1 / (self.odds_high - self.odds_low + 1)

    def render(self) -> str:
        return f"{self.stat}: {self.chance:.3g}, {self.low} to {self.high}"
