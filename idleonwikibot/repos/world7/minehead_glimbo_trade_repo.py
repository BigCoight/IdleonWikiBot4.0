"""One of Glimbo's trades at Minehead: the item it takes, and how its price grows."""

from __future__ import annotations

from idleonwikibot.models.world7.minehead_glimbo_trade import MineheadGlimboTrade
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.entries import in_step

#: The entries of `Research` read in step.
ITEM, COST_GROWTH = 27, 28


class MineheadGlimboTradeRepo(Repository[MineheadGlimboTrade]):
    """`Research[27..28]`, keyed by the trade's position.

    `Minehead("Glimbo_CanAfford", t)` checks the player holds `Research[27][t]`
    against `Minehead("Glimbo_Cost", t)`, which raises `Research[28][t]` to the
    number of trades made.
    """

    sections = ("Research",)
    category = "Worlds/7"

    def build(self) -> None:
        found = in_step(self, "Research", ITEM, COST_GROWTH)
        if found is None:
            return
        for index, (item, cost_growth) in enumerate(zip(*found, strict=True)):
            try:
                row = MineheadGlimboTrade(
                    index=index,
                    item=item,
                    cost_growth=cost_growth,
                )
            except ValueError as error:
                self.version.problem(f"Research[{ITEM}][{index}]: {error}")
                continue
            self.add(str(index), row)
