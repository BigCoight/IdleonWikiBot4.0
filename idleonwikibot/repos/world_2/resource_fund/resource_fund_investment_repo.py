"""The Resource Fund's investments."""

from __future__ import annotations

from idleonwikibot.models.world_2.resource_fund.resource_fund_investment import (
    ResourceFundInvestment,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.places import Place


class ResourceFundInvestmentRepo(Repository[ResourceFundInvestment]):
    """`ResourceFund`, keyed `fund:index`: group `fund` is the fund's tab, row `index` its investment."""

    investments = GroupedSection(ResourceFundInvestment, "ResourceFund", position="index", group="fund")
    place = Place("Resource Fund")
