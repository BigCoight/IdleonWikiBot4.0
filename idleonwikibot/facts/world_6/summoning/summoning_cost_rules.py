"""The cost of an upgrade's next level in the Upgrade Vault, the Grimoire, Summoning, Orion's and Poppy's.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

SUMMONING_COSTS = rules_fact(
    "summoning_cost_rules", "Summoning",
    ("VaultUpgCost", "GrimoireUpgCost", "UpgCost", "OwlCost", "RooCost", "RooCost_T"),
    "the cost of an upgrade's next level in the Upgrade Vault, the Grimoire, Summoning, Orion's and Poppy's",
    page_inputs={"VaultUpgCost": {"L": "UpgVault[Math.round(t)]"}},
    place=Place("Summoning"),
)
