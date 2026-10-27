"""One reward a post office box can hand out, with the odds the game picks it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class PostOfficeReward(Model):
    """A reward, when it comes on offer, and the chance one pick lands on it.

    **The chance is one pick's, with every reward on offer**: the box's loop
    run over every draw it can make, at the shipments that put the last reward
    on offer. A completed order makes one pick, and a second one at a chance
    that grows with the shipments and the streak.
    """

    #: The box's name, as `PostOfficeOrderRepo` keys it.
    box: str
    #: The reward's index in the box's list: 1 is the first, 0 being the box's
    #: pacing row.
    position: Count
    item: str
    quantity: Numeric
    #: The reward's column 2: a pick of it is thrown back until the attempt
    #: (from 0) reaches this.
    thrown_back: Count
    #: The fewest shipments that put the reward on offer.
    least_shipments: Count
    chance: Numeric

    class Meta:
        match_on = "item"
        hide = ("position",)

    def render(self) -> str:
        return f"{self.box} {self.position}: {self.item} ({self.chance:.4f})"
