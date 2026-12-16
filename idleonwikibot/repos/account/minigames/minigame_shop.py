"""Each minigame's upgrades with their price by level, and how a game of Throwy Darts runs."""

from __future__ import annotations

from idleonwikibot.facts.account.minigames.darts_rules import DARTS_RULES
from idleonwikibot.facts.account.minigames.minigame_cost_rules import MINIGAME_COSTS
from idleonwikibot.models.account.minigames.minigame_shop_row import (
    DartsPlay,
    MinigameShopRow,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.account.minigames.darts_streak_facts import DartsStreakFacts
from idleonwikibot.repos.account.minigames.minigame_upgrade_facts import (
    MinigameUpgradeFacts,
)

#: The minigames by the name `MinigameUpgradeFacts` gives them.
HOOPS, DARTS = "Hoops", "Darts"

#: The play's one row.
ONLY = "darts"

#: The second argument of ``HoopsUpgCost`` and ``DartsUpgCost``: the price of the next level, as the
#: upgrade screen asks it.
NEXT_LEVEL = bot_parameter(0, why="the upgrade screen asks the price of the next level: the rule's second argument at 0")


class HoopsUpgradeRepo(MinigameUpgradeFacts):
    """The Hoops upgrades of the minigames' fact, keyed ``Hoops:<index>``."""

    minigame = HOOPS


class DartsUpgradeRepo(MinigameUpgradeFacts):
    """The Darts upgrades of the minigames' fact, keyed ``Darts:<index>``."""

    minigame = DARTS


class HoopsShopRow(MinigameShopRow):
    """A Hoops upgrade with its price by level (``HoopsUpgCost``)."""


class HoopsShop(Combined[HoopsShopRow]):
    """Each Hoops upgrade with ``HoopsUpgCost`` by level."""

    primary = HoopsUpgradeRepo
    joins = (Join(Rule(MINIGAME_COSTS, "HoopsUpgCost", over=HoopsUpgradeRepo, args=("index",), arguments=(NEXT_LEVEL,),
                       mode=Mode.PRICED), into="cost"),)


class DartsShopRow(MinigameShopRow):
    """A Darts upgrade with its price by level (``DartsUpgCost``)."""


class DartsShop(Combined[DartsShopRow]):
    """Each Darts upgrade with ``DartsUpgCost`` by level."""

    primary = DartsUpgradeRepo
    joins = (Join(Rule(MINIGAME_COSTS, "DartsUpgCost", over=DartsUpgradeRepo, args=("index",), arguments=(NEXT_LEVEL,),
                       mode=Mode.PRICED), into="cost"),)


class DartsPlayRepo(Repository[DartsPlay]):
    """One row, keyed `ONLY`: the wind's re-roll and chance from ``darts_rules``, and `DartsStreakFacts`."""

    place = Place("Minigames", plumbing=True)

    streaks: DartsStreakFacts

    def build(self) -> None:
        found = self.fact(DARTS_RULES)
        if found is None:
            return
        self.add(ONLY, DartsPlay(every=found.wind.every, new_wind_chance=found.wind.new_wind_chance,
                                          streaks=self.streaks.as_list))
