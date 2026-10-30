"""One reward of one Arcade bucket, at the chance the bucket's draw gives it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeCodeDraw(Model):
    """One reward of a bucket's code draw (``arcade_grants``' draws): granted when the draw falls from
    ``lower`` to ``upper``, tagged with the bucket's tier."""

    tier: Count
    reward: str
    lower: Numeric
    upper: Numeric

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
    panel_chance: Numeric | None = None
