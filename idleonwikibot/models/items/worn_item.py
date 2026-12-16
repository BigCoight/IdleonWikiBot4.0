"""What a worn item adds to the stats ``TotalStats`` sums."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.items.worn_stat import WornStat, WornTotal
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusGrant


class WornItem(Model):
    """A row whose stats ``TotalStats`` sums into the worn stats: an item worn in a summed slot, an obol,
    or an item on a stand (`WornTotal`); what it adds to each worn stat, nonzero only, in `WornStat`'s
    order, before any multiplier of its total.

    ``repository`` and ``key`` name the row: ``ItemRepo``'s for a worn item or an obol, the stand's own
    repository's for a stand's; ``name`` is the item's. ``total`` is the ``DNSM`` total it is summed into.
    ``gate`` is the ``Gallery`` switch that turns its slot off, None where the slot is always summed;
    ``in_dungeon`` whether its name holds the word that keeps it summed inside a dungeon, where every
    other worn item is skipped.
    """

    repository: str
    key: str
    name: str
    total: WornTotal = WornTotal.WORN
    amounts: dict[WornStat, Count]
    gate: str | None = None
    in_dungeon: bool = False

    class Meta:
        hide = ("key",)

    @property
    def row(self) -> str:
        """The row it is, as `WornItemRepo` keys it: ``{repository}|{key}``."""
        return f"{self.repository}|{self.key}"

    def grant(self, stat: WornStat, stacks: list[str], group: str, divides: bool) -> StatBonusGrant:
        """Its grant to ``stat``: the term ``<total>[<stat>]``, stacking as the stat's rule reads its total."""
        return StatBonusGrant(repository=self.repository, key=self.key, name=self.name, term=f"{self.total}[{stat}]",
                              equipment=stat.label, stacks=stacks, group=group, divides=divides)
