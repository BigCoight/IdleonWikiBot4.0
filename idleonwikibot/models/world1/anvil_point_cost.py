"""The monster drop an Anvil point is bought with."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count


class AnvilPointCost(Model):
    """One step of the Anvil's point cost: the drop paid while few enough are bought.

    The game's ``Costs2TypeAnvilPA`` chain names the drop for the next point
    from the points already bought: ``item`` while that count is at least
    :attr:`bought_from` and below :attr:`bought_below`. The quantity paid is a
    formula of the count (``AnvilProduceStats("Costs2")``) and is not here.
    """

    #: The step's position in the chain, from 0.
    index: Count
    #: The points already bought from which this drop is paid.
    bought_from: Count
    #: The count at which the next drop takes over, or `None` on the last step.
    bought_below: Count | None
    #: The drop's item id.
    item: str

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return f"{self.bought_from}+: {self.item}"
