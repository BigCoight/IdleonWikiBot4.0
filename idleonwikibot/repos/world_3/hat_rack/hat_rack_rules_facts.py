"""HatRackRulesFacts."""

from __future__ import annotations

from idleonwikibot.facts.world_3.hat_rack.hat_rack_rules import HAT_RACK_RULES
from idleonwikibot.models.world_3.hat_rack.hat_rack_rules import HatRackRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class HatRackRulesFacts(OneRowFacts[HatRackRules]):
    """``hat_rack_rules``, published as one row, ``hat_rack``: the multiplier's terms and the unlock."""

    source_fact = HAT_RACK_RULES
    key = "hat_rack"
    place = Place("Hat Rack")
