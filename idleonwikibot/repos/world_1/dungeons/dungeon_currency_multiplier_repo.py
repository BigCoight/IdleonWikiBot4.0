"""DungeonCurrencyMultiplierRepo."""

from __future__ import annotations

from idleonwikibot.facts.world_1.dungeons.dungeon_credit_rules import DUNGEON_CREDIT_RULES
from idleonwikibot.facts.world_1.dungeons.dungeon_currency_pickup import (
    DUNGEON_CURRENCY_PICKUP,
)
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.world_1.dungeons.dungeon_currency_multiplier import (
    DungeonCurrencyMultiplier,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DungeonCurrencyMultiplierRepo(Repository[DungeonCurrencyMultiplier]):
    """The dungeon credit and flurbo, keyed by item, each with the ``dungeon_credit_rules`` branch
    its pick-up multiplies it by (``dungeon_currency_pickup``). **A branch the rules fact does not
    read is a problem.**"""

    place = Place("Dungeons", plumbing=True)

    def build(self) -> None:
        pickup = self.fact(DUNGEON_CURRENCY_PICKUP)
        rules = self.fact(DUNGEON_CREDIT_RULES)
        if pickup is None or rules is None:
            return
        for item, rule, argument in ((pickup.credit, pickup.credit_rule, pickup.credit_argument),
                                     (pickup.flurbo, pickup.flurbo_rule, pickup.flurbo_argument)):
            if rule not in rules.rules:
                self.version.problem(f"DungeonCurrencyMultiplierRepo: {item} is picked up at {rule}, which dungeon_credit_rules does not read")
                continue
            self.add(item, DungeonCurrencyMultiplier(
                item=ItemId(item), fact=DUNGEON_CREDIT_RULES.name, rule=rule, arguments=[argument]))
