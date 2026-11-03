"""The Upgrade Vault."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.account.upgrade_vault.upgrade_vault_hints import (
    UPGRADE_VAULT_HINTS,
)
from idleonwikibot.facts.account.upgrade_vault.upgrade_vault_reads import (
    UPGRADE_VAULT_READS,
)
from idleonwikibot.facts.account.upgrade_vault.upgrade_vault_rules import (
    UPGRADE_VAULT_RULES,
)
from idleonwikibot.models._core.tiered_upgrade import TieredUpgrade, VaultUpgrade
from idleonwikibot.repos._core.misc.upgrades.base import TieredUpgradeRepo
from idleonwikibot.repos._core.places import Place


class VaultUpgradeRepo(TieredUpgradeRepo):
    """`UpgradeVault`, whose rows carry a second description line.

    Each row also takes, from the game's code, the Vault Mastery that boosts it,
    any extra levels its bonus has, its cost's position multiplier, the hint
    the screen writes under it when tapped, and where the code reads its bonus. A build extracted before a fact
    existed leaves its fields ``None``.
    """

    sections = ("UpgradeVault",)
    place = Place("Upgrade Vault")
    facts_optional = True
    row_model: type[TieredUpgrade] = VaultUpgrade

    def build(self) -> None:
        self._rules = self.fact(UPGRADE_VAULT_RULES)
        self._hints = self.fact(UPGRADE_VAULT_HINTS)
        self._reads = self.fact(UPGRADE_VAULT_READS)
        super().build()

    def placed(self, index: int) -> dict[str, Any]:
        hints = {} if self._hints is None else {"hints": self._hints.hints.get(str(index))}
        if self._reads is not None:
            hints["reads"] = self._reads.reads.get(str(index), [])
        rules = self._rules
        if rules is None:
            return hints
        special = rules.special.get(str(index))
        mastery = None
        if index not in rules.plain:
            if special is not None:
                mastery = special.mastery
            else:
                mastery = next((boost for below, boost in rules.ranges if index < below), None)
        return {
            "mastery": mastery,
            "extra_levels": special.extra if special else None,
            "every_levels": special.every if special else None,
            "cost_multiplier": rules.cost_growth ** max(0, index - rules.cost_growth_after),
            **hints,
        }
