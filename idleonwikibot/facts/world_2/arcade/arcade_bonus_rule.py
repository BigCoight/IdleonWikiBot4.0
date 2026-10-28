"""An arcade bonus's value by its level, with the levels past the shop's last ball price.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.rules import FunctionRule, RuleSet
from idleonwikibot.repos._core.places import Place

ARCADE_BONUS = Fact(
    name="arcade_bonus_rule",
    about="an arcade bonus's value by its level, with the levels past the shop's last ball price",
    at=WHOLE_FILE,
    read=RuleSet({"ArcadeBonus": FunctionRule("ArcadeBonus")}),
    gives=Rules,
    place=Place("Arcade"),
)
