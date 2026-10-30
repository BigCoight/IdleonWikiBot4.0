"""The Harp's rules for its note strings and its opal string, from the screen's code."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.the_harp.harp_rules import (
    HARP_RULES,
    HarpRulesRecord,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class HarpRulesRecordFacts(OneRowFacts[HarpRulesRecord]):
    """``harp_rules``, published as one row, ``harp``: how the Harp's note strings share their notes
    and how its opal chance falls."""

    source_fact = HARP_RULES
    key = "harp"
    place = Place("The Caverns", "The Harp")
