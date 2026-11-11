"""The Upgrade Vault as its page lists it: each upgrade with what raises its max level, and Glimbo's trades."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.tiered_upgrade import VaultUpgrade
from idleonwikibot.models._core.types import Count, DisplayText, Numeric
from idleonwikibot.models.account.upgrade_vault.vault_most_upgrade import (
    VaultMostUpgrade,
)
from idleonwikibot.models.world_7.minehead.minehead_glimbo_trade import (
    MineheadGlimboTrade,
)


class VaultTraded(VaultUpgrade):
    """An upgrade with the Glimbo trade raising it (``trade``) and its entry in ``VaultUpgMaxLV_most``'s list
    (``most_listed``), each joined by the upgrade's position; None where there is none."""

    trade: MineheadGlimboTrade | None = None
    most_listed: VaultMostUpgrade | None = None


class VaultListing(VaultTraded):
    """One upgrade by its place, with its max level with every source at its most and what reaches it.

    ``raised_max`` is None where Glimbo trades for the upgrade (trades have no most). ``traded`` and
    ``boosted``: Glimbo trades for it, and the trade's raise is boosted; ``bundled``: the bundle raises it;
    ``listed``: the Event Shop item of ``VaultUpgMaxLV_most`` raises it. Each is False on a build without
    the vault's max-level rule.
    """

    index: Count
    raised_max: Count | None
    traded: bool = False
    boosted: bool = False
    bundled: bool = False
    listed: bool = False


class VaultListingRow(VaultListing):
    """An upgrade with ``VaultUpgCost`` at level ``L`` before discounts, and summed to its raised max."""

    cost: RulePrice | None = None
    total_cost: Numeric | None = None


class VaultRaise(Model):
    """What raises the vault's max levels past their own: the bundle (by its key, and the companion it gives,
    where one does), the levels it adds to each upgrade whose own max reaches ``least``; the Event Shop item
    of ``VaultUpgMaxLV_most`` and its levels, where the build has the rule; and the upgrades none of it
    reaches."""

    bundle: str
    bundle_companion: DisplayText | None
    bundle_adds: Count
    least: Count
    most_shop: Count | None
    most_adds: Count | None
    unreached: list[DisplayText]


class GlimboListing(MineheadGlimboTrade):
    """One of Glimbo's trades, with the vault upgrade it raises; None past the vault's upgrades."""

    upgrade: VaultUpgrade | None = None


class GlimboListingRow(GlimboListing):
    """A trade with ``Glimbo_Cost`` after ``L`` trades, before discounts."""

    cost: RulePrice | None = None
