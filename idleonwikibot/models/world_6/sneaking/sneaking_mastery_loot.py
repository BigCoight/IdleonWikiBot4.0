"""One item a Sneak Mastery rank adds to a sneaking floor's loot."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class SneakingMasteryLoot(Model):
    """An item the game adds to a floor's loot once the account's Sneak Mastery
    rank is high enough, from the ``sneaking_mastery_loot`` code fact.

    Some are added only while a character of one class is on the account
    (Emerald and Firefrost need a Wind Walker).
    """

    #: The Sneak Mastery rank at which the item is added.
    rank: Count
    #: The floor, from 0 (``NinjaInfo[12 + floor]``); the game shows floors from 1.
    floor: Count
    #: The `NjEQ` id.
    item: str
    #: The item's name in `NjEQ`, or ``None`` where `NjEQ` has no such id.
    item_name: DisplayText | None = None
    chance: Numeric
    #: The class id a character on the account must have, or ``None``.
    class_type: Count | None = None
    #: That class's name in `ClassNames`, or ``None``.
    class_name: DisplayText | None = None

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.item_name or self.item} (floor {self.floor + 1}, rank {self.rank})"
