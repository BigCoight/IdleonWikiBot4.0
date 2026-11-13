"""A block of Jelly Operation slots the player may buy."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class JellyPlot(Model):
    """One row of ``Research[50]``: a block of slots, ``across`` wide and ``down`` tall.

    ``first_slot`` is the block's top-left slot, on a board ``width`` slots wide.
    ``number`` counts from 1, as the game's screen does ("Plot N").
    """

    number: Count
    first_slot: Count
    across: Count
    down: Count
    width: Count

    class Meta:
        match_on = "number"
        title = "number"
        hide = ("number",)

    @property
    def slots(self) -> list[int]:
        """Every slot the block opens, row by row."""
        return [self.first_slot + a + self.width * d for d in range(self.down) for a in range(self.across)]

    def render(self) -> str:
        return f"Plot {self.number}"
