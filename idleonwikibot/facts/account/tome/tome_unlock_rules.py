"""The account level each Tome line opens at."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

TOME_UNLOCK = rules_fact(
    "tome_unlock_rules", "Summoning", ("TomeLvReq",),
    "the account level a Tome line opens at, by its place in the Tome's list (from 0)",
    place=Place("Tome"),
)
