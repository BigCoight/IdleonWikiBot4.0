"""``Module:ResourceFund/data.json``: the Resource Fund's investments, their costs and the bonuses they add to.

- **Investments** (`ResourceFundInvestmentRepo`): each fund's investments, with the resource it
  takes, its cost tier, the bonus line it adds to and what it adds.
- **Costs** (`ResourceFundCostRepo`): how many of its resource an investment of each tier takes.
- **Bonus lines** (`ResourceFundBonusLineRepo`): each fund's bonus lines, each the total of the
  investments bought that add to it, with the skill the fund's lines name. The game's padding lines
  are left out.

Only the funds the screen opens are published (`resource_fund_tabs`).

The module joins an investment to its cost by tier and to its bonus line by fund and line.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subject import Subject, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.resource_fund.resource_fund_bonus_line_repo import (
    ResourceFundBonusLineRepo,
    ResourceFundCostRepo,
)
from idleonwikibot.repos.world_2.resource_fund.resource_fund_investment_repo import (
    ResourceFundInvestmentRepo,
)


class ResourceFund(Subject):
    """The Resource Fund's investments, costs and bonus lines, data only: ``Module:ResourceFund`` lays them out."""

    place = Place("Resource Fund")
    table_notes = False

    investments = Values(ResourceFundInvestmentRepo)
    costs = Values(ResourceFundCostRepo, key="tier")
    bonus_lines = Values(ResourceFundBonusLineRepo)
