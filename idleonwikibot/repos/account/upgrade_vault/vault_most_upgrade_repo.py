"""The vault upgrades an Event Shop item raises the max level of, whether Glimbo trades for them or not."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.account.upgrade_vault.vault_most_upgrade import VaultMostUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The entry of `Research` listing the upgrades.
UPGRADES = section_index("Research", "VaultUpgMaxLV_most")


class VaultMostUpgradeRepo(Repository[VaultMostUpgrade]):
    """`Research[63]`, keyed by the upgrade's position in `UpgradeVault`.

    `Summoning("VaultUpgMaxLV_most", t)` is the ``vault_most_rule`` fact's levels
    times the Event Shop item owned where `t` is listed here, else 0; every
    branch of `Summoning("VaultUpgMaxLV", t)` adds it.
    """

    upgrades = Section(Texts, "Research", entry=UPGRADES, one=True, optional=True)
    place = Place("Upgrade Vault")

    def build(self) -> None:
        found = self.upgrades
        if found is None:
            self.version.problem(f"VaultMostUpgradeRepo: Research has no entry {UPGRADES}, which this reads")
            return
        for one in found.values:
            try:
                row = VaultMostUpgrade(upgrade=int(one))
            except ValueError as error:
                self.version.problem(f"Research[{UPGRADES}]: {error}")
                continue
            self.add(str(row.upgrade), row)
