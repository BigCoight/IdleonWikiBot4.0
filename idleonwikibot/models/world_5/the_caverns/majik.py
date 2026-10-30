"""A majik as the Caverns page lists it."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models.world_5.the_caverns.cosmo_upgrade import CosmoUpgrade


class MajikRow(CosmoUpgrade):
    """A Cosmo upgrade with what its level gives (``CosmoBonusQTY``), written in its level."""

    bonus: RulePrice | None = None
