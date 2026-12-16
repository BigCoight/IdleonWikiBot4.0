"""Gambit: each bonus with the points it needs (``GambitPtsREQ``) and its value at the page's Gambit Points
(``GambitBonuses``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.gambit_rules import GAMBIT_RULES
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models.world_5.the_caverns.gambit_bonus import GambitBonus
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared import PricedRepo
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.levelled import AtRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_5.the_caverns.gambit.gambit_bonus_repo import (
    GambitBonusRepo,
)

#: ``GambitPtsREQ``'s second argument where it gives a bonus's need.
NEED = bot_parameter(0, why="GambitPtsREQ's second argument where the rule returns a bonus's points needed")


class GambitRow(GambitBonus):
    """A Gambit bonus with the points it needs and its value at the page's points."""

    points: float | None = None
    at_points: RulePrice | None = None


class GambitNeedRepo(AtRepo):
    """Each bonus's need, as the least whole points reaching it: the game compares the points with the need."""

    place = Place("The Caverns", "Gambit")
    declared = Rule(GAMBIT_RULES, "GambitPtsREQ", over=GambitBonusRepo, args=("index",), arguments=(NEED,), shown="ceil", mode=Mode.AT)


class GambitPointsRepo(PricedRepo):
    """Each bonus by the player's Gambit Points, keyed as `GambitBonusRepo`."""

    place = Place("The Caverns", "Gambit")
    declared = Rule(GAMBIT_RULES, "GambitBonuses", over=GambitBonusRepo, args=("index",), input="gambitPoints", mode=Mode.PRICED)


class Gambit(Combined[GambitRow]):
    """`GambitBonusRepo`'s bonuses with their need as ``points`` and their value at the page's points as
    ``at_points``."""

    primary = GambitBonusRepo
    joins = (
        Join(GambitNeedRepo, drop=("level",), rename={"value": "points"}),
        Join(GambitPointsRepo, into="at_points"),
    )
