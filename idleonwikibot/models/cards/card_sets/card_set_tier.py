"""How a card set's tier is counted, and what each tier of a set needs and gives."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.models.general.skills.skill_exp import SkillExpMultiplier


class CardSetTierCount(Model):
    """The ``card_set_tiers`` record: the Cards screen names a set's next tier
    ``min(held + sixStar, tier) + next``, ``sixStar`` 1 once six-star cards are unlocked and 0 before."""

    held: int
    next: int

    @property
    def most(self) -> int:
        """The last tier a set reaches, six-star cards unlocked."""
        return self.held + 1 + self.next


class CardSetTier(Model):
    """One tier of a card set: the levels its cards need, added up, and what the set then gives."""

    set: str
    tier: Count
    #: The cards the game counts in the set: its slots not named ``Blank``.
    cards: Count
    levels_needed: Count
    bonus: DisplayText
    amount: float
    #: For a set multiplying Skill EXP, the skills it reaches and the ones it does not.
    skills: SkillExpMultiplier | None = None

    def render(self) -> str:
        return f"{self.set} tier {self.tier}: {self.levels_needed} card levels"
