"""One of the Well's sediments."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class WellSediment(Model):
    """A sediment of the Well, and the rock that must be cleared to open it.

    `HolesInfo[21]`. The game starts the sediment's store at minus this
    number, so the Well opens it once that much rock is cleared, and the same
    number raises the sediment's cap: ``SedimentMax`` is
    ``100 * 1.5 ** bar_level * (1 + rocks / 100)``.

    **A sediment's name is not text in the game.** Each is drawn as one glyph
    of `HolesInfo[29][0]`, so the position is the identity.
    """

    #: The position in `HolesInfo[21]`, which is the sediment's slot in the
    #: Hole's resources (`Holes[9][index]`).
    index: Count
    rocks_to_clear: Count

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"sediment {self.index}: {self.rocks_to_clear}"
