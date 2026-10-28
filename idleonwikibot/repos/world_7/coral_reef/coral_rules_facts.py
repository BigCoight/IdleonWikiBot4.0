"""The ``coral_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.coral_reef.coral_rules import CORAL_RULES
from idleonwikibot.models.world_7.coral_reef.coral_rules import CoralRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class CoralRulesFacts(OneRowFacts[CoralRules]):
    """``coral_rules``, published as one row, ``coral``: the Coral Kid's costs, bonuses and unlocks,
    and the Dancing Coral's shrine levels.
    """

    source_fact = CORAL_RULES
    key = "coral"
    place = Place("Coral Reef")
