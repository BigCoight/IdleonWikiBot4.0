"""The card chances Worship trials and trapping roll, each where the code rolls it.

A Worship trial's soul card rolls ``chance > random / CardChanceMulti``, so its chance is ``chance``
times the card drop multiplier. The code rolls it wherever a trial's rewards are given: as the trial
screen hands them out, when its souls are claimed, and when they are deposited to storage. Each place is
a group, ``<behaviour>.<method>``, with the chance written there.

A trap's critter card rolls ``pow(seconds / per_hour * times, power) * CardChanceMulti > percent * random``
on each trap collected, ``seconds`` the time the trap was set; each place that collects a trap is a group.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect, Method
from idleonwikibot.facts.shapes.holes import Number
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The card drop multiplier as the rolls read it.
MULTI_CALL = 'ArbitraryCode("CardChanceMulti")'


def _grouped(read: Json) -> Json:
    return {"groups": read}


class SoulCardChance(Model):
    """One place's soul card chance, before the card drop multiplier."""

    chance: float


class CardSoulChancesRecord(Model):
    """The ``card_soul_chances`` record: each place's rolls, by ``<behaviour>.<method>``."""

    groups: dict[str, list[SoulCardChance]]


class TrapCardChance(Model):
    """One place's critter card roll: ``pow(seconds / per_hour * times, power) * multi > percent * random``."""

    per_hour: float
    times: float
    power: float
    percent: float


class CardTrapChancesRecord(Model):
    """The ``card_trap_chances`` record: each place's rolls, by ``<behaviour>.<method>``."""

    groups: dict[str, list[TrapCardChance]]


CARD_SOUL_CHANCES = Fact(
    name="card_soul_chances",
    at=WHOLE_FILE,
    about="the chance a Worship trial's rewards roll for its soul card, before the card drop multiplier",
    read=Collect(f"$chance > random.randomFloat() / {MULTI_CALL}", holes={"chance": Number()},
                 anchor=Literal("CardsD"), by=Method(), record=_grouped),
    gives=CardSoulChancesRecord,
    place=Place("Cards"),
)

CARD_TRAP_CHANCES = Fact(
    name="card_trap_chances",
    at=WHOLE_FILE,
    about="the roll a collected trap makes for its critter card, by the time the trap was set",
    read=Collect(f"pow($_ / $per_hour * $times, $power) * {MULTI_CALL} > $percent * random.randomFloat()",
                 holes={"per_hour": Number(), "times": Number(), "power": Number(), "percent": Number()},
                 anchor=Literal("Critter"), by=Method(), record=_grouped),
    gives=CardTrapChancesRecord,
    place=Place("Cards"),
)
