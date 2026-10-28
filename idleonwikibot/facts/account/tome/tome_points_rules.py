"""A Tome line's share and points by the player's quantity."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

TOME_POINTS = rules_fact(
    "tome_points_rules", "Summoning", ("TomePCT", "TomePTS"),
    "a Tome line's share and points by the player's quantity",
    place=Place("Tome"),
)
