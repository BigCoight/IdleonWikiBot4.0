"""One reward of one Arcade bucket, at the chance the bucket's draw gives it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeBucketDraw(Model):
    """A reward a bucket grants, in the order the bucket's code draws it.

    ``chance`` is the code's (0 to 1); ``listed`` is what the bucket's panel
    (``ArcadeRewardPossibilities``) says, as a fraction, and None where the
    panel does not list the reward. ``amount`` is the panel's, or None.
    ``bucket`` is the bucket's name (``overrides/names/arcade_buckets.toml``):
    the game names none.
    """

    tier: Count
    bucket: str | None = None
    #: The reward's id (``a27``), as `ArcadeReward` writes it.
    reward: str
    chance: Numeric
    listed: Numeric | None = None
    amount: str | None = None

    class Meta:
        match_on = "reward"

    def render(self) -> str:
        return f"{self.tier}: {self.reward} {float(self.chance):.4g}"
