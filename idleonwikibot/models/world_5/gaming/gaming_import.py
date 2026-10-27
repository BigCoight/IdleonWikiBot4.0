"""One gaming import."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class GamingImport(Model):
    """A gaming import: its texts from `RandoListo2`, its price from `GamingBoxes`.

    Four `RandoListo2` entries line up by position -- name, flavour, effect and
    per-upgrade bonus -- and `GamingBoxes` holds the box the import comes in at
    the same position. ``{`` in the bonus is where the game writes the amount.

    **The unlock cost is two numbers, not one.** The game's `BoxCost` is
    ``cost_mantissa * 10 ** cost_exponent``; the product is arithmetic and is
    not stored here.
    """

    #: Position in the four lists and in `GamingBoxes`.
    index: Count
    name: DisplayText
    flavour: DisplayText
    #: The game splits it on ``|`` into the lines it draws.
    effect: DisplayText
    bonus: DisplayText
    #: `GamingBoxes` column 1.
    cost_mantissa: Numeric
    #: `GamingBoxes` column 2.
    cost_exponent: Count

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
