"""A monument the build has made, as its page lists it: its unlocks by hours and its rewards, each with
the first wave it is offered at and how it stacks in the stats it feeds."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class RewardStacking(Model):
    """How a reward stacks in one stat it feeds: the stat formula's kind of term (``added``, ``percent``,
    ``percent group``, ``multiplier``, ``multiplier group``) and the stat's name (None for an unnamed stat)."""

    kind: str
    stat: str | None


class MonumentUnlockLine(Model):
    """A bonus a monument's hours unlock."""

    hours: Count
    bonus: DisplayText


class MonumentRewardLine(Model):
    """A reward a monument offers: its words, its value per level and whether it decays, the first wave
    it is offered at, and how it stacks: in the stats that read it, or, for the reward the monument's own
    rule reads, the kinds it multiplies the other rewards by."""

    bonus: DisplayText
    decays: bool
    value: Numeric
    curve: LevelCurve | None = None
    wave: Count | None = None
    stacking: list[RewardStacking] = []
    multiplies_rewards: list[str] = []


class MadeMonument(Model):
    """A made monument: one whose rewards are not all the text of an empty slot."""

    monument: Count
    name: DisplayText | None
    unlocks: list[MonumentUnlockLine]
    rewards: list[MonumentRewardLine]
