"""An arcade bonus's value by its level, with the levels past the shop's last ball price."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

ARCADE_BONUS = rules_fact(
    "arcade_bonus_rule", "ArcadeBonus", ("ArcadeBonus",),
    "an arcade bonus's value by its level, with the levels past the shop's last ball price",
    page_inputs={"ArcadeBonus": {"L": "ArcadeUpg[e]", "companion": "Companions(27)"}},
    place=Place("Arcade"),
)
