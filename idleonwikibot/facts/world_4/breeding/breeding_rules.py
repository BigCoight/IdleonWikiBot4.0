"""Breedability's multiplier, an egg rarity's multiplier and the days each shiny level needs.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.rules import BranchRule, ExpressionRule, RuleSet
from idleonwikibot.repos._core.places import Place

BREEDING_RULES = Fact(
    name="breeding_rules",
    at=WHOLE_FILE,
    about="breedability's multiplier, an egg rarity's multiplier and the days each shiny level needs",
    read=RuleSet(
        {
            **{key: BranchRule("Breeding", key) for key in ("2ndMulti", "3rdMulti", "SpecialPassives")},
            "heart": ExpressionRule(
                "the breedability heart",
                (("Math", ".", "min", "(", "9", ",", "Math", ".", "floor", "(", "Math", ".", "pow", "("),
                 ("2ndMulti",), ("_GenINFO", "[", "44"), ("_GenINFO", "[", "46")),
            ),
        },
        block="Breeding",
    ),
    gives=Rules,
    place=Place("Breeding"),
)
