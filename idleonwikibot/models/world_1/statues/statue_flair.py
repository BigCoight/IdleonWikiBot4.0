"""A normal statue's Statue Flair: the marbles each tier costs, and what it multiplies."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class StatueFlairTier(Model):
    """One tier of a statue's flair."""

    #: From 1.
    tier: Count
    #: How many of the statue's marble buying this tier costs.
    cost: Numeric
    #: What the statue EXP of a deposited statue is multiplied by at this tier.
    exp_multi: Numeric


class StatueFlair(Model):
    """One statue's flair, from the Royal Guardian's rules (``RoyalG("SF_…")``).

    A flair multiplies the statue EXP each statue of its kind gives when
    deposited. Its tiers are bought in order, each with the statue's own marble.
    """

    #: The statue's number, from 0: its row of ``StatueInfo``.
    statue: Count
    #: The marble every tier costs.
    marble: str
    #: The Royal Armory upgrade that unlocks flairs, by name.
    unlocked_by: str
    #: Whether the marble drops anywhere a player can reach: on an outpost map
    #: of a world the kingdom reaches (`RoyalOutpostRepo`).
    obtainable: bool
    tiers: list[StatueFlairTier]

    class Meta:
        match_on = "statue"

    def render(self) -> str:
        return f"statue {self.statue}: {self.marble}"
