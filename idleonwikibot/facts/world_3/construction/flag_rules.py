"""A Construction board slot's flag requirement by its slot."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

FLAG_RULES = rules_fact(
    "flag_rules", "WorkbenchStuff", ("FlagReq",),
    "a Construction board slot's flag requirement by its slot",
    place=Place("Construction"),
)
