"""How many of a monster's drop one kill gives, by its chance and the drop rate."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.rules import FunctionRule, RuleSet
from idleonwikibot.repos._core.places import Place

COIN_DROP = Fact(
    name="coin_drop_rule",
    about="how many of a monster's drop one kill gives, by its chance and the drop rate",
    at=WHOLE_FILE,
    read=RuleSet({"DropOdds": FunctionRule("DropOdds")}),
    gives=Rules,
    place=Place("Enemies"),
)
