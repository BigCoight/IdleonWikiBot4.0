"""How the Upgrade Vault's bonuses and costs grow, as ``_customBlock_Summoning`` computes them.

The ``VaultUpgBonus`` branch gives most upgrades ``level * value``; the rest are
multiplied by a Vault Mastery upgrade, chosen by the upgrade's position::

    32==t||1==t||6==t||... ? LV*UpgradeVault[t][5]
    : 0==t ? (LV*UpgradeVault[t][5] + (max(0,LV-25) + (max(0,LV-50) + max(0,LV-100)))) * (1+VaultUpgBonus(32)/100)
    : 60==t ? (... + 2*max(0,LV-100) + ...) * (1+floor(LV/25)/5) * (1+VaultUpgBonus(61)/100)
    : 32>t ? LV*UpgradeVault[t][5] * (1+VaultUpgBonus(32)/100)
    : 61>t ? ... VaultUpgBonus(61) : 89>t ? ... VaultUpgBonus(89) : 0

and the ``VaultUpgCost`` branch raises the cost of the later upgrades by a
growth per position past a point: ``Math.pow(1.1, Math.max(0, t - 61))``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts.account.upgrade_vault.vault_reader import VaultRules
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Special(Model):
    """One value of ``UpgradeVaultRulesRecord.special``, by its key."""

    mastery: int
    extra: list[list[float]]
    every: list[float] | None


class UpgradeVaultRulesRecord(Model):
    """The ``upgrade_vault_rules`` record."""

    plain: list[int]
    special: dict[str, Special]
    ranges: list[list[int]]
    cost_growth: float
    cost_growth_after: int


UPGRADE_VAULT_RULES = Fact(
    name="upgrade_vault_rules",
    at=Block("Summoning"),
    about="which Vault Mastery boosts each Upgrade Vault upgrade, the extra tiers, and the cost growth",
    read=VaultRules(bonus="VaultUpgBonus", cost="VaultUpgCost"),
    gives=UpgradeVaultRulesRecord,
    place=Place("Upgrade Vault"),
)
