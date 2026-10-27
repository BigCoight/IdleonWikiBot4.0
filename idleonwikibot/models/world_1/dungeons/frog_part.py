"""One of Grandfrog's frog parts."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class FrogPart(Model):
    """Where a frog part drops, and what dropping it in the cauldron summons.

    The part's name and description are the item's (`ItemRepo`, ``item``).
    """

    #: The part's number, the ``n`` of ``DungeonA<n>`` and ``MobSpawn<n>``.
    part: Count
    item: str
    #: The monster whose kill drops it, by its id.
    source: str | None = None
    #: The drop's chance in percent, before the drop rate and the party's
    #: ``DungeonStat("DropRate_Adjust")``.
    percent: Numeric | None = None
    #: The monster the cauldron creates for it; `None` where it creates none.
    summons: str | None = None

    class Meta:
        match_on = "part"
        hide = ("source",)

    def render(self) -> str:
        return f"{self.item}: {self.source} {self.percent}% -> {self.summons}"
