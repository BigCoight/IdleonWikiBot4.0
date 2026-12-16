"""Amplifiers: each of the Dawg Den's amplifiers with its most levels (``AmpStoneMAX``) and the formula filling
its effect's ``{``; the Den's score multiplier by each amplifier's level (``AmpMulti``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import DEN_RULES
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_5.the_caverns.the_den.den_amplifier import DenAmplifier
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_5.the_caverns.the_den.amp_debuff_facts import (
    AmpDebuffFacts,
)
from idleonwikibot.repos.world_5.the_caverns.the_den.den_amplifier_repo import (
    DenAmplifierRepo,
)

#: The amplifier levels the page samples, until a fact reads each amplifier's top level.
AMP_LEVELS = pending(range(0, 2), why="fact: each amplifier's top level, AmpStoneMAX(t) in den_rules; the page samples levels 0 and 1")


class AmplifierRow(DenAmplifier):
    """An amplifier with its most levels (``AmpStoneMAX``) and the formula filling its text's ``{``."""

    max_level: Numeric | None = None
    formula: str | None = None


class Amplifier(Combined[AmplifierRow]):
    """`DenAmplifierRepo`'s amplifiers with ``AmpStoneMAX`` as ``max_level`` and their effect's formula."""

    primary = DenAmplifierRepo
    joins = (
        Join(Rule(DEN_RULES, "AmpStoneMAX", over=DenAmplifierRepo, args=("index",), mode=Mode.AT), drop=("level",),
             rename={"value": "max_level"}),
        Join(AmpDebuffFacts, drop=("amplifier",)),
    )


class AmpMultiRepo(SteppedRepo):
    """The Den's score multiplier with one amplifier at each level, every other at none."""

    place = Place("The Caverns", "The Den", plumbing=True)
    declared = Rule(DEN_RULES, "AmpMulti", over=DenAmplifierRepo, args=("index",), slot_by="index", mode=Mode.STEPPED)
    steps = AMP_LEVELS
