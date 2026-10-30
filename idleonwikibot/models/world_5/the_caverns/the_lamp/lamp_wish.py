"""A wish the Lamp grants."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class LampWish(Model):
    """One of ``LampWishes``: its name, price and speech. Its made count is ``Holes[21][index]``."""

    #: The wish's position in the Lamp's list, from 0.
    index: Count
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
        hide = ("index",)
        width = 5
        match_on = "name"

    def render(self) -> str:
        return str(self.name)


class LampWishRow(LampWish):
    """A wish with the bonuses its made count gives (``LampBonuses``), each written in that count."""

    bonuses: list[RulePrice] | None = None
