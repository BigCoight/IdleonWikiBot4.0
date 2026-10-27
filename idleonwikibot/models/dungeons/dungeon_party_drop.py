"""How a dungeon party's size scales each member's drops."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class DungeonPartyDrop(Model):
    """The drop rate multiplier each member of a dungeon party of ``size`` gets."""

    size: Count
    #: ``DungeonStat("DropRate_Adjust")``: every dungeon monster's drop chance
    #: is multiplied by this.
    drop_rate_multiplier: Numeric

    class Meta:
        match_on = "size"

    def render(self) -> str:
        return f"{self.size}: x{self.drop_rate_multiplier:g}"
