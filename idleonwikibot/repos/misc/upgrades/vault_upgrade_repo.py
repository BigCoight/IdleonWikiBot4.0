"""The Upgrade Vault."""

from __future__ import annotations

from idleonwikibot.models.misc.tiered_upgrade import TieredUpgrade, VaultUpgrade
from idleonwikibot.repos.misc.upgrades.base import TieredUpgradeRepo


class VaultUpgradeRepo(TieredUpgradeRepo):
    """`UpgradeVault`, whose rows carry a second description line."""

    sections = ("UpgradeVault",)
    category = "Misc"
    row_model: type[TieredUpgrade] = VaultUpgrade
