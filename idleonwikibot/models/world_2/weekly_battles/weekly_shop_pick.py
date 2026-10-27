"""Which item one Weekly Battles shop pick can be, at one stage of progress."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class WeeklyShopPick(Model):
    """One item a pick can be, at one progress level, and how often.

    The shop's pick is drawn from the week's seed and the account's progress
    level; this is every item that draw can name at that level, with the
    share of seeds that name it.
    """

    #: The shop item's own id (``FoodG``, ``EquipmentStatues``): the prefix of
    #: the item it hands out.
    prefix: str
    #: The progress level, from the game's ladder (1 before any portal).
    level: Count
    #: The map whose portal raises the account to this level; None for level 1.
    map: Count | None = None
    #: The item handed out, by its id.
    item: str
    chance: Numeric

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.prefix} level {self.level}: {self.item} {self.chance:.3f}"
