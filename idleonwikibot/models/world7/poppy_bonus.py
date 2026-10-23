"""One of the bonuses Poppy grants."""

from __future__ import annotations

from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class PoppyBonus(BonusCurved):
    """A bonus of Poppy's, as the side panel of her screen labels it.

    ``Owlz`` rows 10 to 16, column 4. **That column is not the upgrade's own in
    the same row**: the side panel draws column 4 of rows 9 to 16 as a list of
    its own, and rows 10 to 16 are the seven bonuses the game's ``RooBonuses``
    rule computes, in order. ``amount`` is the code's
    (``facts.world7.orion_poppy_bonuses``).
    """

    #: Which of Poppy's bonuses, from 0: ``Owlz`` row ``index + 10``.
    index: Count
    bonus: DisplayText
    #: What the label's ``{`` is for each time the upgrade's levels reach this
    #: bonus, before the game's multipliers. ``None`` where the build's code was not read.
    amount: Numeric | None = None

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.bonus)

    def own_curve(self) -> LevelCurve | None:
        """The bonus is the level times this."""
        return LevelCurve.per_level(self.amount)
