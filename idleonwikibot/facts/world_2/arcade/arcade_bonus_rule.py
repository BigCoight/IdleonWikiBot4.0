"""An arcade bonus's value by its level, with the levels past the shop's last ball price."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

#: The page input for the companion that doubles every bonus, and for the one that raises the Omega level's multiplier.
COMPANION = "companion"
OMEGA_COMPANION = "omega_companion"

ARCADE_BONUS = rules_fact(
    "arcade_bonus_rule", "ArcadeBonus", ("ArcadeBonus",),
    "an arcade bonus's value by its level, with the levels past the shop's last ball price",
    page_inputs={"ArcadeBonus": {"L": "ArcadeUpg[e]", COMPANION: "Companions(27)"}},
    optional_inputs={"ArcadeBonus": {OMEGA_COMPANION: "Companions(178)"}},
    place=Place("Arcade"),
)
