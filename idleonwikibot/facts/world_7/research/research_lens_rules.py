"""How much stronger the Kaleidoscope makes the lenses beside it, and how many of each lens a player holds."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

RESEARCH_LENS_RULES = rules_fact(
    "research_lens_rules", "ResearchStuff", ("Kalei_MultiBase", "MagnifiersOwned", "OpticalMonocleOwned", "KaleidoscopeOwned"),
    "how much stronger the Kaleidoscope makes the lenses beside it, and how many of each lens a player holds",
    place=Place("Research"),
)
