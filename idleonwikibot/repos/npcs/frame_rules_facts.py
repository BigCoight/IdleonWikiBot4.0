"""The ``frame_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.npcs.frame_rules import FRAME_RULES
from idleonwikibot.models.npcs.frame_rules import FrameRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class FrameRulesFacts(OneRowFacts[FrameRules]):
    """``frame_rules``, published as one row, ``frame_rules``: the frames the code picks for NPC and
    scenery animations.
    """

    source_fact = FRAME_RULES
    key = "frame_rules"
    place = Place("NPCs")
