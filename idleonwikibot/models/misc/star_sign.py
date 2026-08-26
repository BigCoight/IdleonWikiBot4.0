"""One star sign."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class StarSign(Model):
    """A sign, its bonuses, and where it sits in the constellation interface.

    Two sections describe one sign. `StarSigns` holds the name and up to three
    bonus lines; `SSignInfoUI` holds the interface position, and is joined by the
    index in its first column rather than by row order -- the game writes that
    index out, so using it is free and using position instead would be an
    assumption.

    The bonus lines are kept as a list. 3.0 joined them into one string with
    spaces, which reads as one sentence and cannot be split again.
    """

    index: Count
    name: DisplayText
    #: One entry per bonus the sign gives. The game's blank `_` is left out.
    bonuses: list[DisplayText] = []

    x: Count = 0
    y: Count = 0
    #: How many signs must be unlocked first.
    previous_required: Count = 0
    cost: Count = 0

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {', '.join(str(b) for b in self.bonuses)}"
