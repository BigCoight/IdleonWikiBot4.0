"""How much stronger the Kaleidoscope makes the lenses beside it."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

RESEARCH_LENS_RULES = rules_fact(
    "research_lens_rules", "ResearchStuff", ("Kalei_MultiBase",),
    "how much stronger the Kaleidoscope makes the lenses beside it",
    place=Place("Research"),
)
