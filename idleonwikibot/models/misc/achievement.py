"""Achievements."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import DisplayText, Numeric


class Achievement(Model):
    """One achievement.

    The row does not say which world it belongs to -- the game groups them in
    fixed-size blocks and the position implies it, so the repository works it out.
    """

    name: DisplayText
    quantity: Numeric
    description: DisplayText
    rewards: DisplayText
    world: str

    class Meta:
        match_on = "name"
        kind = "world"

    def render(self) -> str:
        return self.name
