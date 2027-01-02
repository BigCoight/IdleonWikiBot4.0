"""AtomCollider."""

from __future__ import annotations

from enum import StrEnum
from typing import ClassVar

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import TermRead, WordsInDesc
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class AtomReading(StrEnum):
    """How a stat formula's term reads an atom other than by its bonus: its level in the save."""

    LEVEL = "level"


class AtomCollider(BonusCurved, WordsInDesc):
    """One AtomCollider row."""

    name: DisplayText = column(0)
    growth_factor: Count = column(1)
    base_exponent: Numeric = column(2)
    base_cost: Count = column(3)
    bonus_per_lv: Count = column(4)
    desc: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "name"
        #: ``AtomCost`` with no discount.
        costs = (
            Cost(formula="floor(({base_cost} + {growth_factor} * L) * pow({base_exponent}, L))", currency="Atoms"),
        )

    def render(self) -> str:
        return str(self.name)

    #: ``Atoms[t] × AtomInfo[t][4]`` (``AtomCollider("AtomBonuses")``).
    level_times: ClassVar[str] = "bonus_per_lv"

    def term_read(self, reading: str) -> TermRead | None:
        """The atom's level, read from the save: a number, with no words of the atom's."""
        AtomReading(reading)
        return TermRead(keys=[], words=[""])
