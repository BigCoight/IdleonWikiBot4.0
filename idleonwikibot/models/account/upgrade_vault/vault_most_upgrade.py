"""A vault upgrade an Event Shop item raises the max level of, whether Glimbo trades for it or not."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class VaultMostUpgrade(Model):
    """A vault upgrade ``Summoning("VaultUpgMaxLV_most")`` reaches.

    Read from entry 63 of the ragged ``Research`` list: the ``vault_most_rule``
    fact names the Event Shop item and the levels it adds.
    """

    #: The vault upgrade, by its position in `UpgradeVault`.
    upgrade: Count

    class Meta:
        match_on = "upgrade"
