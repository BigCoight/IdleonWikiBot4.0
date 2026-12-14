"""The Resource Fund's bonus lines and its costs."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import GameTexts, Texts, number_of
from idleonwikibot.models.world_2.resource_fund.resource_fund_bonus_line import (
    ResourceFundBonusLine,
    ResourceFundCost,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The `ResourceFundInfo` entry holding the costs; every other entry is a fund's bonus lines.
COSTS = section_index("ResourceFundInfo", "ResourceFundCosts")

#: What the game pads a fund's unused bonus lines with.
FILLER = "Filler"


class ResourceFundBonusLineRepo(Repository[ResourceFundBonusLine]):
    """`ResourceFundInfo`'s fund entries, keyed `fund:line`: `ResFund_BonTOT(fund, line)` reads entry
    `fund`, line `line`. A line the game calls `Filler` is padding, kept in place and not published."""

    entries = Section(GameTexts, "ResourceFundInfo")
    place = Place("Resource Fund")

    def build(self) -> None:
        for fund, entry in self.entries.items():
            if fund == COSTS:
                continue
            for line, text in enumerate(entry.values):
                self.add(f"{fund}:{line}", ResourceFundBonusLine(fund=fund, line=line, text=text))

    def is_placeholder(self, key: str, value: ResourceFundBonusLine) -> bool:
        return FILLER in str(value.text)


class ResourceFundCostRepo(Repository[ResourceFundCost]):
    """`ResourceFundInfo`'s cost entry, keyed by tier: an investment's `cost_tier` picks its cost."""

    entries = Section(Texts, "ResourceFundInfo")
    place = Place("Resource Fund")

    def build(self) -> None:
        costs = self.entries.get(COSTS)
        if costs is None:
            self.version.problem(f"ResourceFundInfo has no entry {COSTS}, the Resource Fund's costs")
            return
        for tier, cost in enumerate(costs.values):
            self.add(str(tier), ResourceFundCost(tier=tier, cost=number_of(cost)))
