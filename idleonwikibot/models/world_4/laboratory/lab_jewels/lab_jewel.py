"""One lab jewel."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class LabJewel(Model):
    """A jewel: where it sits on the lab board, what it does, what it costs.

    The three cost pairs sit at columns 5 to 10 as item-then-quantity, which is
    why they are assembled by the repository rather than declared as columns:
    a `Component` is two columns, and the game repeats the pair three times.
    """

    name: DisplayText = at(11)
    x: Count = at(0)
    y: Count = at(1)
    #: How far the jewel's effect reaches on the board.
    reach: Numeric = at(2)
    effect: DisplayText = at(3)
    description: DisplayText = at(4)
    bonus_given: Numeric = at(12)

    requirements: list[Component] = []

    class Meta:
        width = 13
        match_on = "name"

    def render(self) -> str:
        return str(self.name)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The row's bonus, a fixed amount written as it is."""
        return BonusFace(name=str(self.name), text=text, fixed=self.bonus_given, fixed_raw=True)

    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the row: its ``effect``."""
        return str(self.effect)
