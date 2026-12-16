"""Lab chips."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.term_row import TermKey, WordsInBonus
from idleonwikibot.models._core.types import DisplayText, Flag, Numeric


class LabChip(Model, WordsInBonus):
    """One lab chip.

    Its three crafting requirements are three (item, quantity) pairs laid out
    consecutively from column 3.
    """

    name: DisplayText = column(0)
    bonus: DisplayText = column(1)
    description: DisplayText = column(2)
    requirements: list[Component] = []
    bool1: Flag = column(9)
    stat: DisplayText = column(10)
    base_value: Numeric = column(11)

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The row's bonus, a fixed amount."""
        return BonusFace(name=str(self.name), text=text, fixed=self.base_value)

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The key a stat formula's term finds the row by: its ``stat``."""
        return [(str(self.stat), None)]
