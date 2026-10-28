"""The ``sneaking_charm_rule`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_6.sneaking.sneaking_charm_rule import SNEAKING_CHARM_RULE
from idleonwikibot.models.world_6.sneaking.sneaking_rules import SneakingRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class SneakingRulesFacts(OneRowFacts[SneakingRules]):
    """``sneaking_charm_rule``, published as one row, ``sneaking``: how a Sneaking charm's bonus grows
    with its level.
    """

    source_fact = SNEAKING_CHARM_RULE
    key = "sneaking"
    place = Place("Sneaking")
