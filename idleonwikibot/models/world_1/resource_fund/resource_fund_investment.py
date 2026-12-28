"""A Resource Fund investment: what it costs and which bonus line it adds to."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import Count, DisplayText, ItemId, Numeric


class ResourceFundInvestment(Model):
    """One row of a `ResourceFund` group: a fund's investment, bought once."""

    fund: Count
    index: Count
    name: DisplayText = column(0)
    #: The item the screen takes: `removeitems(row[1], ResourceFundInfo[costs][row[2]])`.
    resource: ItemId = column(1, refers="ItemRepo")
    #: The cost's place in the fund's cost list (`ResourceFundInfo`'s cost entry).
    cost_tier: Count = column(2)
    #: The fund's bonus line it adds to: `ResFund_BonTOT` adds column 4 to line `row[3]`.
    bonus_line: Count = column(3)
    #: What it adds to its bonus line once bought (`ResFund_Bonuses`).
    bonus: Numeric = column(4)
    #: Unread: nothing in the game reads column 5, which is `_` in every row.
    unread_column_5: DisplayText = column(5, asked=True)
    #: How many of its resource it takes: the fund's cost list at :attr:`cost_tier`.
    cost: Numeric | None = None

    class Meta:
        hide = ("index",)
        title = "name"
        costs = (Cost(formula="{cost}", paid_in="resource", label="Cost", repeats=("cost_tier",)),)

    def render(self) -> str:
        return f"{self.fund}:{self.index} {self.name}"
