"""The totals the game sets anew from each row rather than adding the rows up, by the rule recording it."""

from __future__ import annotations

from idleonwikibot.models.world_4.cape_vine.cape_vine_rules import CapeVineRules
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos.world_4.cape_vine.cape_vine_rules_facts import CapeVineRulesFacts


def set_anew_rules(loader: Loader) -> list[CapeVineRules]:
    """The rules whose rows' stats do not add up: each row sets them from ``stat_start`` plus its own."""
    return [one for one in loader.get(CapeVineRulesFacts).as_list if not one.stats_add_up]
