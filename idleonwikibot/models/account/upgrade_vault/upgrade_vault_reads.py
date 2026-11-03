"""Where the game's code reads each vault upgrade's bonus."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class UpgradeVaultReads(Model):
    """The ``upgrade_vault_reads`` record."""

    #: Each upgrade's index to the expressions its bonus is read in, as the bundle writes them.
    reads: dict[str, list[str]]
    #: The one place reading an upgrade by a computed index: the vault's screen.
    screen: str
