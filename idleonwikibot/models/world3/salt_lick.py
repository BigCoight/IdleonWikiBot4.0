"""SaltLick."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class SaltLick(Model):
    """One SaltLick row."""

    item: DisplayText = column(0)
    desc: DisplayText = column(1)
    base_cost: Count = column(2)
    base_bonus: Numeric = column(3)
    max_level: Count = column(4)
    cost_inc: Numeric = column(5)

    class Meta:
        width = 6
        match_on = "item"

    def render(self) -> str:
        return str(self.item)
