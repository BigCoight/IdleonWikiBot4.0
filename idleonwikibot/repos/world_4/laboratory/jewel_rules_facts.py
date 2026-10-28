"""The ``jewel_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_4.laboratory.jewel_rules import JEWEL_RULES
from idleonwikibot.models.world_4.laboratory.jewel_rules import JewelRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class JewelRulesFacts(OneRowFacts[JewelRules]):
    """``jewel_rules``, published as one row, ``jewels``: which mainframe node multiplies the
    Laboratory's jewels, and which jewels it skips.
    """

    source_fact = JEWEL_RULES
    key = "jewels"
    place = Place("Laboratory")
