"""The Upgrade Vault."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.tiered_upgrade import TieredUpgrade, VaultUpgrade
from idleonwikibot.repos.code_facts import code_fact
from idleonwikibot.repos.misc.upgrades.base import TieredUpgradeRepo

#: The record the facts pass writes the Vault's bonus and cost rules under.
FACT = "upgrade_vault_rules"


class UpgradeVaultRepo(TieredUpgradeRepo):
    """`UpgradeVault`, whose rows carry a second description line.

    Each row also takes, from the game's code, the Vault Mastery that boosts it,
    any extra levels its bonus has, and its cost's position multiplier. A build
    extracted before the fact existed leaves them ``None``.
    """

    sections = ("UpgradeVault",)
    category = "Misc"
    row_model: type[TieredUpgrade] = VaultUpgrade

    def build(self) -> None:
        self._rules = code_fact(self, FACT)
        super().build()

    def placed(self, index: int) -> dict[str, Any]:
        rules = self._rules
        if rules is None:
            return {}
        special = rules["special"].get(str(index))
        mastery = None
        if index not in rules["plain"]:
            if special is not None:
                mastery = special["mastery"]
            else:
                mastery = next((boost for below, boost in rules["ranges"] if index < below), None)
        return {
            "mastery": mastery,
            "extra_levels": special["extra"] if special else None,
            "every_levels": special["every"] if special else None,
            "cost_multiplier": rules["cost_growth"] ** max(0, index - rules["cost_growth_after"]),
        }
