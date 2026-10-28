"""The Equinox bar's fill requirement by total upgrade levels."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

EQUINOX_BAR = rules_fact(
    "equinox_bar_rule", "Dreamstuff", ("BarFillReq",),
    "the Equinox bar's fill requirement by total upgrade levels",
    place=Place("Equinox"),
)
