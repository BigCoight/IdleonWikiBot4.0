"""The terms an egg's rarity enters: its EXP, its rank-up chance, its mob's power."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.one.table_rules import EggRules
from idleonwikibot.repos._core.places import Place

EGG_RULES = Fact(
    name="egg_rules",
    at=WHOLE_FILE,
    about="the terms an egg's rarity enters: its EXP, its rank-up chance, its mob's power",
    read=EggRules(),
    gives=Rules,
    place=Place("Breeding"),
)
