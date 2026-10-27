"""A talent whose highest level is a bubble's level plus a meal's bonus."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class TalentCapBubble(Model):
    """Talent ``talent``'s highest level: bubble ``bubble``'s level plus meal ``meal``'s bonus, at least ``least``."""

    talent: Count
    least: Count
    #: The bubble and the meal, by the game's names.
    bubble: str
    meal: str

    def render(self) -> str:
        return f"talent {self.talent}: max({self.least}, {self.bubble} level + {self.meal})"
