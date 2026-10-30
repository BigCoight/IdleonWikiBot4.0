"""FlurboShop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class DungeonFlurboShop(Model):
    """One row of the game's DungFlurboShop data."""

    int_id: DisplayText = column(0)
    cost: Count = column(1)
    #: 1 where the shop sells the item only after the one before it.
    no_purchases: Count = column(2)
    display_name: DisplayText = column(3)
    description: DisplayText = column(4)
    #: What the shop draws in place of the price while it will not sell the
    #: item yet, its level filled (``facts.world_1.dungeons.flurbo_shop.flurbo_shop_locks``); None
    #: for an item it sells from the start.
    lock: DisplayText | None = None

    class Meta:
        width = 5
        match_on = "int_id"
        hide = ("int_id",)

    def render(self) -> str:
        return str(self.int_id)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The row by its name as the game shows it."""
        return BonusFace(name=self.display_name, text=text)
