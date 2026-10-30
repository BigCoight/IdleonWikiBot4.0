"""Every repository at Upgrade Vault and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.tiered_upgrade import VaultUpgrade as VaultUpgrade
from idleonwikibot.models.account.upgrade_vault.vault_most_upgrade import (
    VaultMostUpgrade as VaultMostUpgrade,
)
from idleonwikibot.repos.account.upgrade_vault.vault_most_upgrade_repo import (
    VaultMostUpgradeRepo as VaultMostUpgradeRepo,
)
from idleonwikibot.repos.account.upgrade_vault.vault_upgrade_repo import (
    VaultUpgradeRepo as VaultUpgradeRepo,
)
