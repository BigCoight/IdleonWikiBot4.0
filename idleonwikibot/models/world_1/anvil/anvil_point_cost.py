"""The monster drop an Anvil point is bought with."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class AnvilPointCost(Model):
    """One step of the Anvil's point cost: the drop paid while few enough are bought.

    The game's ``Costs2TypeAnvilPA`` chain names the drop for the next point
    from the points already bought: ``item`` while that count is at least
    :attr:`bought_from` and below :attr:`bought_below`. Each point's quantity
    is the game's ``AnvilProduceStats("Costs2")`` of the count; :attr:`total`
    is the step's, every point from :attr:`bought_from` to :attr:`last_point`
    with no bubble's reduction. The last step runs to the most points drops buy.
    """

    #: The step's position in the chain, from 0.
    index: Count
    #: The points already bought from which this drop is paid.
    bought_from: Count
    #: The count at which the next drop takes over, or `None` on the last step.
    bought_below: Count | None
    #: The drop's item id.
    item: str
    #: The last point the step buys, counting from 1.
    last_point: Count | None = None
    #: The drops the step's points cost together.
    total: Count | None = None

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.bought_from}+: {self.item}"
