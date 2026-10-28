"""The ``max_level_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.plumbing.rules.max_level_rules import MAX_LEVEL_RULES
from idleonwikibot.models._core.max_level_rules import MaxLevelRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class MaxLevelRulesFacts(OneRowFacts[MaxLevelRules]):
    """``max_level_rules``, published as one row, ``max_level_rules``: the max levels the game raises
    past their default, and what raises each.
    """

    source_fact = MAX_LEVEL_RULES
    key = "max_level_rules"
    place = Place("Rules")
