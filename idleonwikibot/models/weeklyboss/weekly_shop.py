"""One line of the weekly boss shop."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.enums.weekly_shop_section import WeeklyShopSection
from idleonwikibot.models.types import Count, DisplayText, Numeric


class WeeklyShop(Model):
    """A purchasable, and which half of the shop sells it.

    `WeeklySHOP` is two groups: twelve interface unlocks and nine real items.
    The group's position is the only thing that distinguishes them, so it is
    carried on the row as an enum rather than left to the export's ordering.
    """

    name: DisplayText = at(0)
    cost: Numeric = at(1)
    internal_name: str = at(2)
    #: `filler` on every interface row, real text on the item rows.
    description: DisplayText = at(3)
    x1: Count = at(4)

    section: WeeklyShopSection = WeeklyShopSection.UI

    class Meta:
        width = 5
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} ({self.cost})"
