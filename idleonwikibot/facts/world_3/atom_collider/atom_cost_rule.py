"""An atom's cost by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

ATOM_COST = rules_fact(
    "atom_cost_rule", "AtomCollider", ("AtomCost",),
    "an atom's cost by its level",
    place=Place("Atom Collider"),
)
