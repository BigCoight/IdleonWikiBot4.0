"""One of the Emperor's bonuses."""

from __future__ import annotations

from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class EmperorBonus(BonusCurved):
    """A bonus the Emperor grants, and every position that grants it.

    The section is three parallel lists rather than a table of rows: the first
    holds the text, the second the value, and the third is 48 bonus ids. The
    game reads all three together::

        entry = EmperorBon[2][n]
        DNSM.EmperorBon[entry] += EmperorBon[1][entry]

    -- so the third list says *which* bonus a position grants and the second
    says how much it adds. ``awarded_at`` is that third list read the other way
    round, which loses nothing: every one of the 48 positions belongs to exactly
    one of these twelve rows.

    What a position *is* -- an Emperor level, a win, something else -- the bundle
    does not say. It is a position in that list and the field says only that.
    """

    #: The number the third list holds, and the slot the game accumulates into.
    id: Count
    bonus: DisplayText
    #: How much one grant of this bonus adds.
    value: Numeric
    #: Positions in ``EmperorBon[2]`` that grant this bonus, lowest first.
    awarded_at: list[Count]

    class Meta:
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        return f"{self.id}: {self.bonus} ({self.value})"

    def own_curve(self) -> LevelCurve | None:
        """This much each time the bonus is awarded (``Thingies("EmperorBon")``)."""
        return LevelCurve.per_level(self.value)
