"""One post office box: what it asks for, and what it pays."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, Numeric


class PostOfficePart(Model):
    """One line of a box's order or reward list.

    ``base`` is the quantity at the first level and ``increment`` the factor each
    level multiplies it by.
    """

    item: str = at(0)
    base: Numeric = at(1)
    increment: Numeric = at(2)

    class Meta:
        width = 3
        match_on = "item"

    def render(self) -> str:
        return f"{self.base}x {self.item} (+{self.increment})"


class PostOfficeExtra(Model):
    """The one row in each box's reward group that is five wide, not three.

    Not a reward line: it is the box's pacing. The game reads it when a box
    changes order -- how many of the orders and rewards are on offer, and how
    many deliveries widen each -- and when an order completes.
    """

    #: Delivery boxes a completed order adds.
    boxes_per_order: Numeric = at(0)
    #: How many of the box's orders are on offer at first.
    starting_orders: Numeric = at(1)
    #: How many of the box's rewards are on offer at first.
    starting_rewards: Numeric = at(2)
    #: Deliveries it takes to put one more order on offer.
    deliveries_per_order: Numeric = at(3)
    #: Half the deliveries it takes to put one more reward on offer.
    deliveries_per_reward: Numeric | None = at(4, late=True, default=None)

    class Meta:
        show = ("boxes_per_order", "deliveries_per_order")

    def render(self) -> str:
        return (
            f"{self.boxes_per_order}, {self.starting_orders}, {self.starting_rewards}, "
            f"{self.deliveries_per_order}, {self.deliveries_per_reward}"
        )


class PostOfficeOrder(Model):
    """A box, keyed by the name the wiki gives it."""

    index: Count
    name: str
    orders: list[PostOfficePart] = []
    rewards: list[PostOfficePart] = []
    #: The one five-wide row that opens each box's reward group.
    extra: PostOfficeExtra | None = None

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.name}: {len(self.orders)} orders, {len(self.rewards)} rewards"
