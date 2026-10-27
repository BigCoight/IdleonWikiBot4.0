"""How a Royale plant's crown is picked once one is found."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class GamingCrowns(Model):
    """How a found crown is picked, and the screen's own "1 in N" (the ``gaming_crowns`` fact)."""

    #: The crown's row (its plant) is the number of rolls, up to ``row_rolls``,
    #: that come under ``row_chance`` in a row; its column (the plant's
    #: evolution) the same with ``column_rolls`` and ``column_chance``.
    row_rolls: int
    row_chance: float
    column_rolls: int
    column_chance: float
    #: The screen's "1 in N" multiplies by this for every crown reclaimed.
    display_growth: float

    def render(self) -> str:
        return f"rows {self.row_rolls} at {self.row_chance}, columns {self.column_rolls} at {self.column_chance}"

    class Meta:
        hide = ("row_chance", "row_rolls")
