"""One post office box: what it asks for, and what it pays."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, Numeric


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
        leaf = True
        match_on = "item"

    def render(self) -> str:
        return f"{self.base}x {self.item} (+{self.increment})"


class PostOfficeExtra(Model):
    """The one row in each box's reward group that is five wide, not three.

    Not a reward line -- it has two values too many and its first is always 1.
    3.0 called the whole row `coinRewards` and nothing in the bundle says so, so
    the five values keep neutral names and are asked about as columns of
    `PostOfficePossibleOrders`.
    """

    x1: Numeric = at(0)
    x2: Numeric = at(1)
    x3: Numeric = at(2)
    x4: Numeric = at(3)
    x5: Numeric = at(4)

    class Meta:
        width = 5
        leaf = True

    def render(self) -> str:
        return f"{self.x1}, {self.x2}, {self.x3}, {self.x4}, {self.x5}"


class PostOffice(Model):
    """A box, keyed by the name the wiki gives it."""

    index: Count
    name: str
    orders: list[PostOfficePart] = []
    rewards: list[PostOfficePart] = []
    #: The one five-wide row that opens each box's reward group.
    extra: PostOfficeExtra | None = None

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.orders)} orders, {len(self.rewards)} rewards"
