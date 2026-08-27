"""Research grid bonuses."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ResearchGridBonus(Model):
    """One square of the research grid.

    The game's row does not carry the square's number; its position in the table
    *is* the number, so the repository supplies it.
    """

    square: Count = column(0)
    name: DisplayText = column(1)
    x1: Numeric = column(2)
    x2: Numeric = column(3)
    x3: Numeric = column(4)
    x4: Numeric = column(5)
    bonus: DisplayText = column(6)

    class Meta:
        width = 7
        match_on = "square"
        # Keyed by the square's number, and the game gives it a name.
        title = "name"

    def render(self) -> str:
        return f"{self.square}: {self.name}"
