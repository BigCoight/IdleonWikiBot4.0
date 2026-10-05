"""ArcadeBonus."""

from __future__ import annotations

from idleonwikibot.models.base import column, held
from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.common.scaling import Scaling
from idleonwikibot.models.types import DisplayText


class ArcadeBonus(BonusCurved):
    """One ArcadeBonus row."""

    effect: DisplayText = column(0)
    #: How the bonus grows with the level of the arcade upgrade: the game's own
    #: function and the two arguments it takes. Columns 1, 2 and 3, gathered
    #: rather than spread, because what a coefficient means depends on which
    #: function is beside it.
    scaling: Scaling | None = held(x1=1, x2=2, func=3)
    type: DisplayText = column(4)
    lvl_up_text: DisplayText = column(5)

    class Meta:
        width = 7

    def own_curve(self) -> LevelCurve | None:
        """The bonus's scaling."""
        return LevelCurve.of(self.scaling)
