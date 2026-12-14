"""One line of the weekly boss shop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText, Numeric
from idleonwikibot.models.world_2.weekly_battles.weekly_shop_section import (
    WeeklyShopSection,
)


class WeeklyBossShop(Model):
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
    #: The developer's notes ask it as a question -- `Do we get a literal item
    #: in our inventory that is exactly the same as #3 word` -- and the rows
    #: answer it: the four set to 1 are the Pink Headband, the Crow Perch and
    #: the two pocketwatches, each a single item id at `internal_name`, while
    #: talent books and 100 gold food are 0.
    grants_named_item: Count = at(4)

    section: WeeklyShopSection = WeeklyShopSection.UI
    #: A talent book's talent id (``TalentOrder`` at the book's slot) and the
    #: levels the purchase rolls it at; none on a row that is not a book.
    book_talent: int | None = None
    book_least_level: int | None = None
    book_most_level: int | None = None

    class Meta:
        width = 5
        match_on = "name"
        hide = ("internal_name",)

    def render(self) -> str:
        return f"{self.name} ({self.cost})"
