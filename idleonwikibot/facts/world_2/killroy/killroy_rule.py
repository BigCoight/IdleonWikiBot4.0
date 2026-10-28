"""Killroy Prime's damage percent by total kills, and its cap on damage."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.one.table_rules import KillroyRules
from idleonwikibot.repos._core.places import Place

KILLROY_RULE = Fact(
    name="killroy_rule",
    at=WHOLE_FILE,
    about="Killroy Prime's damage percent by total kills, and its cap on damage",
    read=KillroyRules(),
    gives=Rules,
    place=Place("Killroy"),
)
