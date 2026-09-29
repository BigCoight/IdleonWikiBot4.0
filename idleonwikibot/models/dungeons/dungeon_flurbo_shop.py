"""FlurboShop."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText


class DungeonFlurboShop(Model):
    """One row of the game's DungFlurboShop data."""

    int_id: DisplayText = column(0)
    cost: Count = column(1)
    no_purchases: Count = column(2)
    display_name: DisplayText = column(3)
    description: DisplayText = column(4)

    class Meta:
        width = 5
        match_on = "int_id"

    def render(self) -> str:
        return str(self.int_id)
