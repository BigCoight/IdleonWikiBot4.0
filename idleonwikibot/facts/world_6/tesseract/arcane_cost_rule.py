"""A Tesseract upgrade's cost by its level and position."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

ARCANE_COST = rules_fact(
    "arcane_cost_rule", "ArcaneType", ("ArcaneUpgCost",),
    "a Tesseract upgrade's cost by its level and position",
    place=Place("Tesseract"),
)
