"""One reward of one Arcade bucket, at the chance the bucket's draw gives it."""

from __future__ import annotations

from decimal import Decimal

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models._core.units import PercentFigure


class ArcadeCodeDraw(Model):
    """One reward of a bucket's code draw (``arcade_grants``' draws): granted when the draw falls from
    ``lower`` to ``upper``, tagged with the bucket's tier."""

    tier: Count
    reward: str
    lower: Numeric
    upper: Numeric

    @property
    def whole(self) -> bool:
        """Whether the draw spans every roll: the jackpot's, which grants every reward its panel lists."""
        return (self.lower, self.upper) == (0, 1)

    @property
    def chance(self) -> float:
        """The span between the thresholds, as the short decimals they are written as (``.65 - .64`` is
        ``.01``, where the doubles' difference is not)."""
        return float(Decimal(repr(self.upper)) - Decimal(repr(self.lower)))

    def render(self) -> str:
        return f"{self.tier}: {self.reward} {self.lower}-{self.upper}"


class ArcadeDraw(Model):
    """A reward a bucket's code draws, in the order it draws them, at its chance (0 to 1)."""

    tier: Count
    #: The reward's id (``a27``), as `ArcadeReward` writes it.
    reward: str
    chance: Numeric

    class Meta:
        match_on = "reward"

    def render(self) -> str:
        return f"{self.tier}: {self.reward} {self.chance}"


class ArcadeBucketDraw(ArcadeDraw):
    """A drawn reward with the bucket panel's listing (``ArcadeRewardPossibilities``): its amount and its
    chance as the panel writes it, a percent (``Percent``), None where the panel does not list the reward."""

    amount: str | None = None
    panel_chance: PercentFigure | None = None
