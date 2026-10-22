"""One of the three bonuses a post office box offers."""

from __future__ import annotations

from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.common.scaling import Scaling
from idleonwikibot.models.types import DisplayText, Numeric


class PostOfficeUpgrade(BonusCurved):
    """One of the three bonuses a post office box offers."""

    bonus: DisplayText
    #: How the bonus grows with the boxes invested in it: the game's own
    #: function and the two arguments it takes. One field rather than three,
    #: because what a coefficient means depends on the function beside it.
    #:
    #: Assembled by the repository: these three are not a row of their own but
    #: three of every four values in a repeating group, so there is no column to
    #: bind them to.
    scaling: Scaling | None = None
    bonus_key: str
    # Thresholds are fractional: 24.9, 99.9.
    investment_req: Numeric

    class Meta:
        match_on = "bonus"
        hide = ("bonus_key",)

    def render(self) -> str:
        return self.bonus

    def own_curve(self) -> LevelCurve | None:
        """The bonus's scaling."""
        return LevelCurve.of(self.scaling)
