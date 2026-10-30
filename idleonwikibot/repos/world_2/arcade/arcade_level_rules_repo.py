"""The Arcade Shop's rules at the levels each treats on its own: the price of reaching a level past
the gold balls, and a bonus's value there, with and without the companion the rule doubles it for."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_bonus_rule import ARCADE_BONUS
from idleonwikibot.facts.world_2.arcade.arcade_cost_rule import ARCADE_COST
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.levelled import Tested, TestedRepo
from idleonwikibot.repos._core.places import Place

#: The bonus the shared levels are read on: the rules test the level alone, alike for every bonus.
FIRST = bot_parameter(0, why="the bonus row ArcadeBonus's shared level tests run on; they test the level alone, so any row answers alike")
#: The companion the bonus rule doubles a bonus for, owned.
OWNED = bot_parameter(1, why="a page input the bot sets: the companion the rule tests, owned")


class ArcadeLevelPriceRepo(TestedRepo):
    """``ArcadeCost`` at each level it prices on its own, keyed by the level that price reaches."""

    place = Place("Arcade")
    tested = Tested(ARCADE_COST, "ArcadeCost", arguments=(FIRST,), offset=1)


class ArcadeLevelBonusRepo(TestedRepo):
    """``ArcadeBonus`` at each level it multiplies on its own, on the first bonus."""

    place = Place("Arcade")
    tested = Tested(ARCADE_BONUS, "ArcadeBonus", arguments=(FIRST,))


class ArcadeLevelCompanionRepo(TestedRepo):
    """``ArcadeBonus`` at the same levels with the companion it reads owned."""

    place = Place("Arcade")
    tested = Tested(ARCADE_BONUS, "ArcadeBonus", arguments=(FIRST,), page={"companion": OWNED})
