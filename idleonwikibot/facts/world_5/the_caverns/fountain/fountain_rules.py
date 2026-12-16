"""What a Fountain upgrade's bonus gives, as its screen reads it."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

FOUNTAIN_RULES = rules_fact(
    "fountain_rules", "Holes2",
    ("Fount_CurrencyKEEP", "FountainBar_ActiveSpdMulti", "Fount_RoyalMulti", "Fount_LuckyCoinValuePER",
     "SpacesOwned", "MaxStackSize", "Fount_MarblePerFill", "FountainBar_DoWeHave", "FountainBar_REQ",
     "FountainBar_Speed"),
    "what a Fountain upgrade's bonus gives, as its screen reads it",
    place=Place("The Caverns", "Fountain"),
)
