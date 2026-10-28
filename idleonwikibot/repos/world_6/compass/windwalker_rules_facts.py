"""The ``windwalker_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_6.compass.windwalker_rules import WINDWALKER_RULES
from idleonwikibot.models.world_6.compass.windwalker_rules import WindwalkerRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class WindwalkerRulesFacts(OneRowFacts[WindwalkerRules]):
    """``windwalker_rules``, published as one row, ``windwalker``: the Wind Walker's abomination HP and
    weaknesses and the Compass upgrades' cost.
    """

    source_fact = WINDWALKER_RULES
    key = "windwalker"
    place = Place("Compass")
