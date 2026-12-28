"""SaltLick."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDesc
from idleonwikibot.models._core.types import (
    Count,
    DisplayText,
    Numeric,
    ShippedName,
)


class SaltLick(BonusCurved, WordsInDesc):
    """One SaltLick row."""

    item: DisplayText = column(0)
    desc: DisplayText = column(1)
    base_cost: Count = column(2)
    base_bonus: Numeric = column(3)
    max_level: Count = column(4)
    cost_inc: Numeric = column(5)

    #: The upgrade item's shipped name -- `Refinery1` is `Redox Salts`.
    display_name: ShippedName = None

    class Meta:
        width = 6
        match_on = "item"
        costs = (Cost(formula="floor({base_cost} * pow({cost_inc}, L))", paid_in="item", levels="max_level"),)

    def render(self) -> str:
        return str(self.item)

    #: ``level × SaltLicks[e][3]`` (``SaltLick``).
    level_times: ClassVar[str] = "base_bonus"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A salt lick by its name as the game shows it."""
        return BonusFace(name=self.display_name, text=text, curve=counted(self.bonus_curve))
