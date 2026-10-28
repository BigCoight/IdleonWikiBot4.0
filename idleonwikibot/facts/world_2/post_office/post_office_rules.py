"""A post office box's bonus by the boxes a character has put in it."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

POST_OFFICE_RULES = rules_fact(
    "post_office_rules", "PostOfficeINFO", ("BonusAmount",),
    "a post office box's bonus by the boxes a character has put in it",
    place=Place("Post Office"),
)
