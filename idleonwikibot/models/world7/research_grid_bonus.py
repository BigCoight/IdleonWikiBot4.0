"""Research grid bonuses."""

from __future__ import annotations

from idleonwikibot.models.base import column
from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ResearchGridBonus(BonusCurved):
    """One square of the research grid.

    The game's row does not carry the square's number; its position in the table
    *is* the number, so the repository supplies it beside the row rather than as
    a column of it. Every column number below is the game's own.
    """

    square: Count
    name: DisplayText = column(0)
    #: `Grid_MaxLV` is this, rounded.
    max_level: Numeric = column(1)
    #: `Grid_Bonus` is this times the square's level, times its multipliers.
    bonus_per_level: Numeric = column(2)
    #: Unread: nothing in the game reads column 3, which is `0` in all 60 rows.
    unread_column_3: Numeric = column(3, asked=True)
    #: Unread: nothing in the game reads column 4, which is `0` in all 60 rows.
    unread_column_4: Numeric = column(4, asked=True)
    bonus: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "square"
        # Keyed by the square's number, and the game gives it a name.
        title = "name"

    def render(self) -> str:
        return f"{self.square}: {self.name}"

    def own_curve(self) -> LevelCurve | None:
        """The bonus is the level times this."""
        return LevelCurve.per_level(self.bonus_per_level)
