"""CapeVineRulesFacts."""

from __future__ import annotations

from idleonwikibot.facts.world_4.cape_vine.cape_vine_rules import CAPE_VINE_RULES
from idleonwikibot.models.world_4.cape_vine.cape_vine_rules import CapeVineRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class CapeVineRulesFacts(OneRowFacts[CapeVineRules]):
    """``cape_vine_rules``, published as one row, ``cape_vine``: the multiplier, golden vines and unlock."""

    source_fact = CAPE_VINE_RULES
    key = "cape_vine"
    place = Place("Cape Vine")
