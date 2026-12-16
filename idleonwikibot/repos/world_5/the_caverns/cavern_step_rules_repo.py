"""The Caverns' growing costs and targets, each a rule run at a step the page lists: the Dawg Den's next
opal, a Bravery wave's HP, the bell's next ping and the Gloomies' next opal."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import CAVERN_RULES
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule

#: The bell method whose pings the page's ping table prices.
PINGED_METHOD = bot_parameter(1, why="the bell method whose pings the page's ping table prices: the second method, the one priced by pings")


class HoundOpalScoreRepo(SteppedRepo):
    """The Dawg Den score for the next opal, by the opals earned, as the screen rounds it."""

    place = Place("The Caverns", plumbing=True)
    declared = Rule(CAVERN_RULES, "HoundNextOpalScoreReq", shown="round", mode=Mode.STEPPED)


class BraveryWaveHpRepo(SteppedRepo):
    """A Bravery wave's HP, by the waves beaten (kept by the monument's screen), as the screen rounds it."""

    place = Place("The Caverns", plumbing=True)
    declared = Rule(CAVERN_RULES, "Bravery_MonsterHP", input="wave", shown="round", mode=Mode.STEPPED)


class BellPingCostRepo(SteppedRepo):
    """What the bell's next ping costs, by the pings bought, as the screen floors it."""

    place = Place("The Caverns", plumbing=True)
    declared = Rule(CAVERN_RULES, "BellEXPreq", arguments=(PINGED_METHOD,), field="Bell second method pings",
                      shown="floor", mode=Mode.STEPPED)


class GloomieKillsRepo(SteppedRepo):
    """The Gloomies to defeat for the next opal before any kills, by the opals earned."""

    place = Place("The Caverns", plumbing=True)
    declared = Rule(CAVERN_RULES, "MushKillsLeft", field="Gloomie opals earned", shown="round", mode=Mode.STEPPED)


class MonarchHpRepo(SteppedRepo):
    """The Monarch's HP, by the Gloomie opals earned."""

    place = Place("The Caverns", plumbing=True)
    declared = Rule(CAVERN_RULES, "MonarchHP", shown="round", mode=Mode.STEPPED)
