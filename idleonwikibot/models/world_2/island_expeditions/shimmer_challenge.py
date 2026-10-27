"""One Shimmer Island challenge."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ShimmerChallenge(Model):
    """A weekly Shimmer Island challenge and the score its Shimmers are counted against."""

    index: Count
    challenge: DisplayText
    #: The score the challenge divides the player's by.
    threshold: Numeric
    #: The Shimmers at the threshold, and the most the challenge gives.
    shimmers_at_threshold: Count
    most_shimmers: Count
    #: The least whole score that gives the most.
    score_for_most: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.index}: {self.threshold:g}, most at {self.score_for_most:g}"
