"""LampWish."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, Numeric


class LampWish(Model):
    """One LampWish row."""

    name: DisplayText = column(0)
    #: `LampWishCost = floor(wishes_taken * cost_increment + this)`, for every wish but
    #: the first and third.
    base_cost: Numeric = column(1)
    #: What each wish already taken adds to the cost.
    cost_increment: Numeric = column(2)
    #: Unread: nothing in the game reads column 3, which is `0` or `1`.
    unread_column_3: Numeric = column(3, asked=True)
    desc: DisplayText = column(4)

    class Meta:
        width = 5
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
