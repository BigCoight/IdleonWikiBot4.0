"""The game's base-10 and base-2 logarithms, which its rules call."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.rules import FunctionRule, RuleSet
from idleonwikibot.repos._core.places import Place

LOG_RULES = Fact(
    name="log_rules",
    about="the game's base-10 and base-2 logarithms, which its rules call",
    at=WHOLE_FILE,
    read=RuleSet({"getLOG": FunctionRule("getLOG"), "Log2": FunctionRule("Log2")}),
    gives=Rules,
    place=Place("Rules"),
)
