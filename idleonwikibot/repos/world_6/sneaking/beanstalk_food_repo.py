"""The golden foods the Beanstalk takes, each stack's bonus run from the game's rule."""

from __future__ import annotations

from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.plumbing.rules.log_rules import LOG_RULES
from idleonwikibot.facts.world_6.sneaking.beanstalk_bonus import BEANSTALK_BONUS
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.sneaking.beanstalk_food import BeanstalkFood
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_repo import ItemRepo

RULE = "Beanstalk"
LOG10 = "getLOG"

#: The stack tiers: the Gold Food Beanstalk opens 10,000, Supersized Gold
#: Beanstacking 100,000, and Sad Urie's rock 1 million. The rule's stack is
#: ``1e3 * 10^tier``.
TIERS = bot_parameter((1, 2, 3), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class BeanstalkFoodRepo(Repository[BeanstalkFood]):
    """One row per food, keyed by its item, in the stalk's order.

    The rule multiplies by ``GfoodBonusMULTI``, every golden food bonus a player
    has; it is run at 1, the food's base.
    """

    ninja = Section(Texts, "NinjaInfo")
    place = Place("Sneaking")

    item_list: ItemRepo

    def build(self) -> None:
        fact, rules, logs = self.fact(BEANSTALK_BONUS), self.rules(BEANSTALK_BONUS), self.rules(LOG_RULES)
        if fact is None or rules is None or logs is None:
            return
        found = list(self.ninja[int(fact.list_)].values)[int(fact.offset)::int(fact.stride)]
        for place, item in enumerate(found):
            food = self.item_list.get(str(item))
            data = getattr(getattr(food, "specific", None), "golden_food_data", None)
            if data is None:
                self.version.problem(f"{BEANSTALK_BONUS.name}: the Beanstalk's food {item} is not a golden food")
                continue
            amount: float = data.amount
            bonuses = []
            for tier in TIERS:
                stalk = [0] * len(found)
                stalk[place] = tier
                bindings: dict[str, Evaluated] = {
                    "DNSM": {"h": {"GfoodBonus": 0, "GfoodBonusMULTI": 1, "GfoodMap": {"h": {"Amount": amount}}}},
                    "Ninja": {104: stalk},
                    f"{LOG10}(...)": logs[LOG10].run,
                }
                try:
                    bonuses.append(rules[RULE].run(place, bindings=bindings))
                except RuleRefused as error:
                    self.refused(f"{BEANSTALK_BONUS.name}", error)
                    return
            row = BeanstalkFood(place=place, item=str(item), effect=str(data.effect), stacks=[int(1e3 * 10**t) for t in TIERS], bonuses=bonuses)
            self.add(row.item, row)
