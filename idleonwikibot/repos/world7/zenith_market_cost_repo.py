"""What a Zenith Market level costs, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.zenith_market_cost import ZenithMarketCost
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "zenith_market_cost"

#: The one row.
ONLY = "zenith"


class ZenithMarketCostRepo(Repository[ZenithMarketCost]):
    """`_customblocks` ``zenith_market_cost``: one row.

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
