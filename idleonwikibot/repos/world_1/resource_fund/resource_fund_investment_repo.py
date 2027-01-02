"""The Resource Fund's investments."""

from __future__ import annotations

from idleonwikibot.models.world_1.resource_fund.resource_fund_investment import (
    ResourceFundInvestment,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_1.resource_fund.resource_fund_bonus_line_repo import (
    ResourceFundCostRepo,
)
from idleonwikibot.repos.world_1.resource_fund.resource_fund_tabs_facts import (
    closed_funds,
)


class ResourceFundInvestmentRepo(Repository[ResourceFundInvestment]):
    """`ResourceFund`, keyed `fund:index`: group `fund` is the fund's tab, row `index` its investment."""

    investments = GroupedSection(ResourceFundInvestment, "ResourceFund", position="index", group="fund")
    costs: ResourceFundCostRepo
    place = Place("Resource Fund")

    def build(self) -> None:
        super().build()
        for one in self.as_list:
            tier = self.costs.get(str(one.cost_tier))
            one.cost = None if tier is None else tier.cost

    def is_placeholder(self, key: str, value: ResourceFundInvestment) -> bool:
        """An investment of a fund the screen does not open."""
        return value.fund in closed_funds(self)
