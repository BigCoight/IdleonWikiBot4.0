"""The Upgrade Vault as its page lists it: each upgrade with its max level at its most, ``VaultUpgCost`` by level
and summed to that max; what raises the max levels; Glimbo's trades with ``Glimbo_Cost`` by trade."""

from __future__ import annotations

from idleonwikibot.facts.world_6.summoning.summoning_cost_rules import SUMMONING_COSTS
from idleonwikibot.facts.world_7.minehead.glimbo_cost_rule import GLIMBO_COST
from idleonwikibot.models._core.max_level_rules import VaultMax, VaultMost
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.tiered_upgrade import VaultUpgrade
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.account.upgrade_vault.vault_listing import (
    VaultListing,
    VaultRaise,
    VaultTraded,
)
from idleonwikibot.models.world_7.minehead.minehead_glimbo_trade import (
    MineheadGlimboTrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.account.upgrade_vault.vault_most_upgrade_repo import (
    VaultMostUpgradeRepo,
)
from idleonwikibot.repos.account.upgrade_vault.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.plumbing.rules.max_level_rules_facts import MaxLevelRulesFacts
from idleonwikibot.repos.plumbing.rules.vault_most_facts import VaultMostFacts
from idleonwikibot.repos.world_7.minehead.minehead_glimbo_trade_repo import (
    MineheadGlimboTradeRepo,
)


def _vault_max(rules: MaxLevelRulesFacts) -> VaultMax | None:
    found = rules.row()
    return found.vault if found is not None else None


class VaultTradedRepoRow(VaultTraded):
    """An upgrade with the Glimbo trade raising it and its entry in ``VaultUpgMaxLV_most``'s list (`VaultTraded`)."""


class VaultTradedRepo(Combined[VaultTradedRepoRow]):
    """Each upgrade of `VaultUpgradeRepo` with the Glimbo trade raising it and its entry in the list of
    ``VaultUpgMaxLV_most``, by its position."""

    primary = VaultUpgradeRepo
    joins = (Join(MineheadGlimboTradeRepo, by="vault_upgrade", to="position", into="trade"),
             Join(VaultMostUpgradeRepo, by="upgrade", to="position", into="most_listed"))


def _listing(index: int, one: VaultTraded, rule: VaultMax | None, most: VaultMost | None) -> VaultListing:
    """An upgrade's max level with every source at its most: its own where the build has no rule; none where
    Glimbo trades for it; else its own, the bundle's levels where its own reaches the rule's least, and the
    Event Shop item's where its list names it."""
    own = int(one.max_level)
    if rule is None:
        return VaultListing.from_record(one, index=index, raised_max=own)
    traded = one.trade is not None
    listed = most is not None and one.most_listed is not None
    bundled = traded or own >= rule.least
    shop = most.adds if most is not None and listed else 0
    raised = None if traded else own + (rule.bundle_adds if bundled else 0) + shop
    return VaultListing.from_record(one, index=index, raised_max=raised, traded=traded,
                                    boosted=one.trade is not None and one.trade.vault_raise_boosted,
                                    bundled=bundled, listed=listed)


class VaultListingRepo(Repository[VaultListing]):
    """Each upgrade of `VaultTradedRepo` by its name, with its place and its max level at its most: what Glimbo
    trades for, the bundle (``max_level_rules``) and the Event Shop item of ``VaultUpgMaxLV_most`` raise."""

    place = Place("Upgrade Vault")

    upgrades: VaultTradedRepo
    max_rules: MaxLevelRulesFacts
    most_rule: VaultMostFacts

    def build(self) -> None:
        rule, most = _vault_max(self.max_rules), self.most_rule.row()
        for index, (key, one) in enumerate(self.upgrades.items()):
            self.add(key, _listing(index, one, rule, most))


class VaultCappedRepo(Repository[VaultListing]):
    """The upgrades of `VaultListingRepo` with a max level at their most: those Glimbo does not trade for."""

    place = Place("Upgrade Vault")

    listings: VaultListingRepo

    def build(self) -> None:
        for key, one in self.listings.items():
            if one.raised_max is not None:
                self.add(key, one)


class VaultShopRow(VaultListing):
    """An upgrade with ``VaultUpgCost`` at level ``L`` before discounts, and summed to its raised max."""

    cost: RulePrice | None = None
    total_cost: Numeric | None = None


class VaultShop(Combined[VaultShopRow]):
    """Each upgrade of `VaultListingRepo` with ``VaultUpgCost`` by level and summed to its max at its most."""

    primary = VaultListingRepo
    joins = (
        Join(Rule(SUMMONING_COSTS, "VaultUpgCost", over=VaultListingRepo, args=("index",),
                  mode=Mode.PRICED), into="cost"),
        Join(Rule(SUMMONING_COSTS, "VaultUpgCost", over=VaultCappedRepo, field="raised_max", args=("index",),
                  mode=Mode.SUMMED), rename={"total": "total_cost"}),
    )


class VaultRaiseRepo(Repository[VaultRaise]):
    """One row, keyed ``vault``: what raises the vault's max levels (`VaultRaise`); none on a build without
    the rule."""

    place = Place("Upgrade Vault", plumbing=True)

    listings: VaultListingRepo
    max_rules: MaxLevelRulesFacts
    most_rule: VaultMostFacts
    companions: CompanionRepo

    def build(self) -> None:
        rule, most = _vault_max(self.max_rules), self.most_rule.row()
        if rule is None:
            return
        companion = next((one for one in self.companions.as_list if one.bundle == rule.bundle), None)
        unreached = [one.name for one in self.listings.as_list
                     if not one.traded and not one.listed and int(one.max_level) < rule.least]
        self.add("vault", VaultRaise.from_record(
            rule, bundle_companion=companion.display_name if companion is not None else None,
            most_shop=most.shop if most is not None else None, most_adds=most.adds if most is not None else None,
            unreached=unreached))


class GlimboListingRepoRow(MineheadGlimboTrade):
    """One of Glimbo's trades, with the vault upgrade it raises; None past the vault's upgrades."""

    upgrade: VaultUpgrade | None = None


class GlimboListingRepo(Combined[GlimboListingRepoRow]):
    """Each of Glimbo's trades (`MineheadGlimboTradeRepo`), with the vault upgrade it raises (by its position)."""

    primary = MineheadGlimboTradeRepo
    joins = (Join(VaultUpgradeRepo, on="vault_upgrade", to="position", into="upgrade"),)


class GlimboShopRow(GlimboListingRepoRow):
    """A trade with ``Glimbo_Cost`` after ``L`` trades, before discounts."""

    cost: RulePrice | None = None


class GlimboShop(Combined[GlimboShopRow]):
    """Each of Glimbo's trades with ``Glimbo_Cost`` after ``L`` trades, before discounts."""

    primary = GlimboListingRepo
    joins = (Join(Rule(GLIMBO_COST, "Glimbo_Cost", over=GlimboListingRepo, args=("index",),
                       mode=Mode.PRICED), into="cost"),)
