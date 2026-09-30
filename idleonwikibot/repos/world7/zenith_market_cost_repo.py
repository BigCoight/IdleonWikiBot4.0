"""What a Zenith Market level costs, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.zenith_market_cost import ZenithMarketCost
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "zenith_market_cost"

#: The one row.
ONLY = "zenith"


class ZenithMarketCostRepo(Repository[ZenithMarketCost]):
    """What a Zenith Market level costs, from
    ``_customBlock_Thingies("ZenithMarketCost")``: one row, ``zenith``, from the
    ``zenith_market_cost`` code fact.

    Level ``LV`` of purchase ``t`` costs ``LV + base * growth ** LV``, where
    ``base`` and ``growth`` are columns ``base_column`` and ``growth_column`` of
    the purchase's `ZenithMarket` row, floored while the cost is below
    ``floor_below`` (`ZenithMarketCost.level`, `ZenithMarketCost.to_max`).

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Zenith Market's costs were not read")
            return
        self.add(ONLY, ZenithMarketCost(**found))
