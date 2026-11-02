"""What a worn item adds to the stats ``TotalStats`` sums."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.items.worn_stat import WornStat


class WornItem(Model):
    """An item ``TotalStats`` sums from its slot: what it adds to each worn stat, nonzero only, in
    `WornStat`'s order.

    ``gate`` is the ``Gallery`` switch that turns its slot off, None where the slot is always summed;
    ``in_dungeon`` whether its name holds the word that keeps it summed inside a dungeon, where every
    other item is skipped.
    """

    amounts: dict[WornStat, Count]
    gate: str | None = None
    in_dungeon: bool = False
