"""The golden foods the Beanstalk takes, each stack's bonus run from the game's rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world6.beanstalk_food import BeanstalkFood
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import RuleRefused, game_rules
from idleonwikibot.repos.item.item_repo import ItemRepo

FACT, RULE = "beanstalk_bonus", "Beanstalk"
LOGS, LOG10 = "log_rules", "getLOG"

#: The stack tiers: the Gold Food Beanstalk opens 10,000, Supersized Gold
#: Beanstacking 100,000, and Sad Urie's rock 1 million. The rule's stack is
#: ``1e3 * 10^tier``.
TIERS = (1, 2, 3)


class BeanstalkFoodRepo(Repository[BeanstalkFood]):
    """One row per food, keyed by its item, in the stalk's order.

    The rule multiplies by ``GfoodBonusMULTI``, every golden food bonus a player
    has; it is run at 1, the food's base.
    """

    sections = ("NinjaInfo", FACTS)
    category = "Worlds/6"

    item_list: ItemRepo

    def build(self) -> None:
        fact, rules, logs = code_fact(self, FACT), game_rules(self, FACT), game_rules(self, LOGS)
        if fact is None or rules is None or logs is None:
            return
        entries: list[Any] = self.section("NinjaInfo")
        found = list(entries[int(fact["list"])])[int(fact["offset"])::int(fact["stride"])]
        for place, item in enumerate(found):
            food = self.item_list.get(str(item))
            data = getattr(getattr(food, "specific", None), "golden_food_data", None)
            if data is None:
                self.version.problem(f"{FACT}: the Beanstalk's food {item} is not a golden food")
                continue
            bonuses = []
            for tier in TIERS:
                stalk = [0] * len(found)
                stalk[place] = tier
                bindings = {
                    "DNSM": {"h": {"GfoodBonus": 0, "GfoodBonusMULTI": 1, "GfoodMap": {"h": {"Amount": data.amount}}}},
                    "Ninja": {104: stalk},
                    f"{LOG10}(...)": logs[LOG10].run,
                }
                try:
                    bonuses.append(rules[RULE].run(place, bindings=bindings))
                except RuleRefused as error:
                    self.version.problem(f"{FACT}: {error}")
                    return
            row = BeanstalkFood(place=place, item=str(item), effect=str(data.effect), stacks=[int(1e3 * 10**t) for t in TIERS], bonuses=bonuses)
            self.add(row.item, row)
