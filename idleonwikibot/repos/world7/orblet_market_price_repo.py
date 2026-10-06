"""What each level of an Orblet Shop upgrade costs, run from the game's rule."""

from __future__ import annotations

from idleonwikibot.facts.rules import RuleRefused
from idleonwikibot.facts.world7.royal_guardian_rules import ORBLET_MARKET_RULES
from idleonwikibot.models.world7.orblet_market_price import OrbletMarketPrice
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.world7.orblet_market_upgrade_repo import OrbletMarketUpgradeRepo

#: The code fact holding the shop's rules.
RULES = "orblet_market_rules"

#: Where the shop's levels are kept, as the rule reads it.
LEVELS = "RoyalG"


class OrbletMarketPriceRepo(Repository[OrbletMarketPrice]):
    """One row per `OrbletMarketUpgradeRepo` upgrade, keyed by its name.

    Each level's price is ``OrbletMarketCost`` run with the upgrade's level bound
    and ``OrbletMarket`` as the game holds it. **A price is what the shop asks
    at a level, not what a purchase takes**: Glorification sets its level rather
    than raising it, and takes the price after; `OrbletGlorificationRepo` says
    what it takes.
    """

    sections = ("OrbletMarket",)
    category = "Worlds/7"

    upgrades: OrbletMarketUpgradeRepo

    def build(self) -> None:
        rules = self.rules(ORBLET_MARKET_RULES)
        if rules is None:
            return
        rule = rules["OrbletMarketCost"]
        table = self.section("OrbletMarket")
        for position, upgrade in enumerate(self.upgrades.as_list):
            try:
                prices = [
                    rule.run(position, 0, bindings={
                        LEVELS: {23: {position: level}},
                        "CustomLists": {"h": {"OrbletMarket": table}},
                        "DNSM": {"h": {}},
                    })
                    for level in range(int(upgrade.max_level))
                ]
            except RuleRefused as error:
                self.version.problem(f"{type(self).__name__}: {upgrade.name}: {error}")
                continue
            self.add(str(upgrade.name), OrbletMarketPrice(name=str(upgrade.name), position=position, prices=prices))
