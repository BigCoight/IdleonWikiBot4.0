"""One line of the Tome."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric


class Tome(Model):
    """A tome line: what it counts, and how that becomes a score.

    ``ui_position`` comes from `NinjaInfo[32]`, which the game annotates as
    `isTomeUnlocked` and which holds the order the interface lists these in. A
    line the game does not list keeps a position past the end of that list
    rather than colliding at zero.
    """

    name: DisplayText
    key_quantity: Count
    scaling: DisplayText
    total_value: Count
    #: `filler` on most rows, a number on the rest.
    decimal_display: MaybeNumeric = None
    description: DisplayText = ""
    ui_position: Count = 0

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
