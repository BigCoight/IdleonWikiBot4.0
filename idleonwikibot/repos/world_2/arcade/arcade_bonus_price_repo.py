"""An Arcade Shop bonus's price by level and its gold balls to the last gold ball level, from ``ArcadeCost``
(without the Gold Ball Stamp, and with it past the floor the rule holds it at); and the bonus at that
level and at the shop's top, from ``ArcadeBonus``."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_bonus_rule import ARCADE_BONUS
from idleonwikibot.facts.world_2.arcade.arcade_cost_rule import ARCADE_COST
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.declared import Priced, PricedRepo
from idleonwikibot.repos._core.levelled import At, AtRepo, Summed, SummedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_level_rules_repo import OWNED
from idleonwikibot.repos.world_2.arcade.arcade_shop_bonus_repo import ArcadeShopBonusRepo

#: The Gold Ball Stamp's bonus past the floor ``ArcadeCost`` holds its discount at.
FULL_STAMP = bot_parameter(100, why="a page input the bot sets: the stamp's bonus past the rule's floor")


class ArcadeBonusPriceRepo(PricedRepo):
    """``ArcadeCost`` for each bonus, written in the bonus's level."""

    place = Place("Arcade")
    priced = Priced(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, args=("index",))


class ArcadeCostToMaxRepo(SummedRepo):
    """The gold balls a bonus costs from level 0 to its last gold ball level."""

    place = Place("Arcade")
    summed = Summed(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, upto="max_level", args=("index",))


class ArcadeCostToMaxReducedRepo(SummedRepo):
    """The same with the Gold Ball Stamp past its floor."""

    place = Place("Arcade")
    summed = Summed(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, upto="max_level", args=("index",),
                    page={"stamp": FULL_STAMP})


class ArcadeMaxBonusRepo(AtRepo):
    """``ArcadeBonus`` for each bonus at its last gold ball level."""

    place = Place("Arcade")
    at_level = At(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopBonusRepo, at="max_level", args=("index",))


class ArcadeTopBonusRepo(AtRepo):
    """``ArcadeBonus`` for each bonus at the shop's top, with the companion it reads owned."""

    place = Place("Arcade")
    at_level = At(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopBonusRepo, at="top_level", args=("index",),
                  page={"companion": OWNED})
