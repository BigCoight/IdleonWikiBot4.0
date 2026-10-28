"""The ``jelly_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.jelly_operation.jelly_rules import JELLY_RULES
from idleonwikibot.models.world_7.jelly_operation.jelly_rules import JellyRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class JellyRulesFacts(OneRowFacts[JellyRules]):
    """``jelly_rules``, published as one row, ``jelly``: the Jelly Operator's upgrade costs,
    obstructions, cell stats and level scaling.
    """

    source_fact = JELLY_RULES
    key = "jelly"
    place = Place("Jelly Operation")
