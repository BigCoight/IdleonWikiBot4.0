"""GamingSuperbits."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, cut_from
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText

#: Where a superbit's words turn to the running total its screen fills from the save, in turn:
#: ``(})`` the count, ``Total Bonus`` the total.
SAVE_FILLED = ("(})", "Total Bonus")


class GamingSuperbit(Model):
    """One GamingSuperbits row."""

    description: DisplayText = column(0)
    #: `SuperbitCost = this * 10 ** cost_exponent`.
    cost_mantissa: Count = column(1)
    #: The power of ten in the cost.
    cost_exponent: Count = column(2)
    name: DisplayText = column(3)

    class Meta:
        width = 4
        match_on = "description"

    def render(self) -> str:
        return str(self.description)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A superbit by its name, its words up to the total its screen fills from the save (`SAVE_FILLED`)."""
        for phrase in SAVE_FILLED:
            text = cut_from(text, phrase)
        return BonusFace(name=str(self.name), text=text)
