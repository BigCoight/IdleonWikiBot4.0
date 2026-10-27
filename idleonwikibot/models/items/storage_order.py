"""The order inventory bags and storage chests are listed in."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, Flag, ShippedName


class StorageOrder(Model):
    """Where one bag or chest sits in the game's own ordering.

    Source row, three columns::

        8  0  InvBag9

    The order is not the same as the item's id and not the same as its position
    in the array -- `InvStorage14` sits at order 14 while `InvStorage15` sits at
    13 -- so it has to be read rather than counted.
    """

    order: Count = column(0)

    #: Whether the bag can be got at all. The game ships several it has not
    #: released; they are real rows with a real order, so they are kept and
    #: flagged rather than dropped.
    obtainable: Flag = column(1)

    bag: str = column(2)

    #: The bag's shipped name -- `InvBag9` is `Wolf Fur Bag`. `None` for the
    #: nine the game has not released, which have no definition to name them.
    display_name: ShippedName = None

    class Meta:
        width = 3
        match_on = "bag"
        hide = ("order",)

    def render(self) -> str:
        return f"{self.bag} ({self.order})"
