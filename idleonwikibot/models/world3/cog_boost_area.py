"""One boost area a Construction cog can reach."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count


class CogBoostArea(Model):
    """One entry of `CogMatrices`: the board cells a boost cog affects.

    Each offset is `[dx, dy]`, added to the cog's own cell when the board is
    drawn. **Which entry belongs to which boost cog is not in the data**: the
    drawing code takes the index from a counter, not from the cog's id, so the
    index is published and the cog it belongs to is not claimed. Entries 6 and 7
    are the single offset `[0, 0]`.
    """

    index: Count
    #: `[dx, dy]` pairs, in the game's order.
    offsets: list[list[Count]]

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return f"area {self.index}: {len(self.offsets)} cell(s)"
