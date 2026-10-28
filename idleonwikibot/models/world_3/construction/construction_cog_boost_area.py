"""One boost area a Construction cog can reach."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class ConstructionCogBoostArea(Model):
    """One entry of `CogMatrices`: the board cells a boost cog affects.

    Each offset is `[dx, dy]`, added to the cog's own cell when the board is
    drawn. **The board picks the entry by the cog's area word**
    (``"adjacent" == _GenINFO[15]`` sets entry 0, and so on), so the word is
    read from that drawing by the extract stage (``facts.world_3.construction.cog_areas``).
    Entries 6, 7 and 9 are picked by no word on 1.22; ``row`` and ``column``
    are drawn in code and pick no entry.
    """

    index: Count
    #: `[dx, dy]` pairs, in the game's order.
    offsets: list[list[Count]]
    #: The area word that picks this entry, or `None` where no word does -- or
    #: where the build's code was not read for it.
    area_word: str | None = None

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"area {self.index}: {len(self.offsets)} cell(s)"
