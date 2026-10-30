"""One of the three bonuses a post office box offers."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column, held
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.types import DisplayText, Numeric


class PostOfficeUpgrade(BonusCurved):
    """One of the three bonuses a post office box offers."""

    bonus: DisplayText = column(3)
    #: How the bonus grows with the boxes invested in it: the game's own
    #: function and the two arguments it takes. One field rather than three,
    #: because what a coefficient means depends on the function beside it.
    #:
    #: Assembled by the repository: these three are not a row of their own but
    #: three of every four values in a repeating group, so there is no column to
    #: bind them to.
    scaling: Scaling | None = held(x1=0, x2=1, func=2)
    bonus_key: str = column(4)
    # Thresholds are fractional: 24.9, 99.9.
    investment_req: Numeric = column(5)

    class Meta:
        match_on = "bonus"
        hide = ("bonus_key",)

    def render(self) -> str:
        return self.bonus

    #: The bonus's scaling.
    scaled_by: ClassVar[str] = "scaling"
