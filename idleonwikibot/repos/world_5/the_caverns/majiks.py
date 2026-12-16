"""Majiks: each Cosmo upgrade with what its level gives (``CosmoBonusQTY``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import MAJIK_RULES
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models.world_5.the_caverns.cosmo_upgrade import CosmoUpgrade
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_5.the_caverns.cosmo_upgrade_repo import CosmoUpgradeRepo


class MajikRow(CosmoUpgrade):
    """A Cosmo upgrade with what its level gives (``CosmoBonusQTY``), written in its level."""

    bonus: RulePrice | None = None


class Majik(Combined[MajikRow]):
    """`CosmoUpgradeRepo`'s upgrades with ``CosmoBonusQTY`` by level as ``bonus``."""

    primary = CosmoUpgradeRepo
    joins = (Join(Rule(MAJIK_RULES, "CosmoBonusQTY", over=CosmoUpgradeRepo, args=("group", "index"), mode=Mode.PRICED), into="bonus"),)
