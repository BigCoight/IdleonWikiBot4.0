"""The Arcane Cultist crystal's bonus by kills on the map."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

ARCANE_RULES = rules_fact(
    "arcane_rules", "ArcaneType", ("ArcaneMapMulti",),
    "the Arcane Cultist crystal's bonus by kills on the map",
    place=Place("Tesseract"),
)
