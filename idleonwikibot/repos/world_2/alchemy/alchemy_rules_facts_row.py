"""The ``alchemy_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_2.alchemy.alchemy_rules import ALCHEMY_RULES
from idleonwikibot.models.world_2.alchemy.alchemy_rules import AlchemyRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class AlchemyRulesFacts(OneRowFacts[AlchemyRules]):
    """``alchemy_rules``, published as one row, ``alchemy``: what a cauldron's next bubble needs, a
    vial's liquid per level and max level, and the vial roll.
    """

    source_fact = ALCHEMY_RULES
    key = "alchemy"
    place = Place("Alchemy")
