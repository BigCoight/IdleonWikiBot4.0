"""One of Glimbo's trades at Minehead: the item it takes, and how its price grows."""

from __future__ import annotations

from idleonwikibot.models.world_7.minehead.minehead_glimbo_trade import (
    MineheadGlimboTrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.entries import in_step
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Research` read in step.
ITEM, COST_GROWTH, VAULT_UPGRADE, VAULT_RAISE_BOOSTED = section_indexes(
    "Research",
    "Glimbo_CanAfford",
    "Glimbo_Cost",
    "MineheadGlimboTradeVaultUpgrade",
    "MineheadGlimboTradeVaultRaiseBoosted",
)


class MineheadGlimboTradeRepo(Repository[MineheadGlimboTrade]):
    """`Research[27..28]`, keyed by the trade's position.

    `Minehead("Glimbo_CanAfford", t)` checks the player holds `Research[27][t]`
    against `Minehead("Glimbo_Cost", t)`, which raises `Research[28][t]` to the
    number of trades made. `Summoning("VaultUpgMaxLV", u)` raises vault
    upgrade `u = Research[26][t]` by the trades made of `t`, multiplied by one
    plus grid bonus 169 and event-shop bonus 40 where `Research[29][t]` is 1.
    """

    sections = ("Research",)
    place = Place("Minehead")

    def build(self) -> None:
        found = in_step(
            self, "Research", ITEM, COST_GROWTH, VAULT_UPGRADE, VAULT_RAISE_BOOSTED
        )
        if found is None:
            return
        for index, (item, cost_growth, vault_upgrade, vault_raise_boosted) in enumerate(
            zip(*found, strict=True)
        ):
            try:
                row = MineheadGlimboTrade(
                    index=index,
                    item=item,
                    cost_growth=cost_growth,
                    vault_upgrade=vault_upgrade,
                    vault_raise_boosted=str(vault_raise_boosted) == "1",
                )
            except ValueError as error:
                self.version.problem(f"Research[{ITEM}][{index}]: {error}")
                continue
            self.add(str(index), row)
