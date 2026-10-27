"""One entry of a sneaking floor's loot table."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText, Numeric


class SneakingLoot(Model):
    """An item a sneaking floor can drop, and its chance.

    One pair of a `NinjaInfo[12 + floor]` entry, which alternates item id and
    chance.
    """

    #: The `NjEQ` id, which is also the stem of the item's picture.
    item: str
    #: The item's name in `NjEQ`, or ``None`` where `NjEQ` has no such id.
    item_name: DisplayText | None = None
    chance: Numeric

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.item_name or self.item} ({self.chance:g})"
