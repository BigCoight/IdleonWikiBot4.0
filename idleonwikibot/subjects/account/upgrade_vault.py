"""``Module:UpgradeVault/data.json``: the Upgrade Vault's upgrades, Glimbo's trades, and what raises max levels.

- **upgrades** (`VaultUpgradeListing`): each upgrade in the game's order: its two lines, amount per level and the
  levels past which it gains more, its own max level and its max with every source at its most (none where
  Glimbo trades for it), the upgrades it needs bought first, its base cost and growth, ``VaultUpgCost`` as a
  formula on ``L`` and summed to that max, the Vault Mastery boosting it, the hints its screen writes when
  tapped, a generated note where the code's effect differs from the text, and what can raise its max level
  (``raised_by``).
- **glimbo** (`GlimboShop`): each of Glimbo's trades: the item it takes, the vault upgrade whose max level it
  raises, whether the Glimbo VIP Pass doubles that raise (``bogo``), and ``Glimbo_Cost`` after ``L`` trades.
- **max_levels** (`VaultRaiseListing`): what raises a vault max level past its own: the bundle, Glimbo's trades
  and what boosts them, the Event Shop item of ``VaultUpgMaxLV_most``, and the upgrades none of it reaches.

Prices are a fresh account's: no discount is owned.
"""

from __future__ import annotations

from idleonwikibot.core.bonuses.text_effect import vault_mismatches
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki import vault_words as words
from idleonwikibot.core.wiki.effect_notes import vault_note
from idleonwikibot.core.wiki.numbers import nonzero
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import yes_no
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.account.upgrade_vault.vault_listing import (
    GlimboListingRow,
    VaultListingRow,
    VaultRaise,
)
from idleonwikibot.models.plumbing.bonus_index.mismatch_row import MismatchRow
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.account.upgrade_vault import vault_listing_repo as vault
from idleonwikibot.repos.account.upgrade_vault.vault_listing_repo import (
    VaultRaiseRepo,
    VaultShop,
)
from idleonwikibot.repos.account.upgrade_vault.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_7.research.research_grid_bonus_repo import (
    ResearchGridBonusRepo,
)
from idleonwikibot.subjects._core.bonus_shown import FeedShown
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import BonusListingRow
from idleonwikibot.views.plumbing.bonus_index.stat_feeds import StatFeed, StatFeeds

#: The rule raising a vault upgrade's max level.
VAULT_MAX = "Summoning.VaultUpgMaxLV"

#: The one row of the vault's sources.
VAULT = "vault"


class VaultBoosterRow(Model):
    """A term of ``VaultUpgMaxLV``: its bonus, named among the stat's (``name``, ``item`` its name before it was
    told apart); whether it is the Event Shop item of ``VaultUpgMaxLV_most`` (``most_item``), and whether it is
    a Research grid square, read by its level (``grid``)."""

    term: str
    name: str
    item: str | None
    bonus: BonusListingRow
    most_item: bool
    grid: bool


class VaultBoosters(View[VaultBoosterRow]):
    """Each bonus `StatFeeds` names for ``VaultUpgMaxLV``, by its term."""

    sections = ()
    place = Place("Upgrade Vault")
    source = "derived"

    feeds: StatFeeds
    raised: VaultRaiseRepo
    event_shop: EventShopUpgradeRepo

    def build(self) -> None:
        found = self.raised.get(VAULT)
        shop = found.most_shop if found is not None else None
        for one in self.feeds.of_stat(VAULT_MAX):
            self.add(one.term, VaultBoosterRow.from_record(one, item=one.item, most_item=shop is not None and self._shop_index(one) == shop,
                                                           grid=one.bonus.repository == ResearchGridBonusRepo.__name__))

    def _shop_index(self, one: StatFeed) -> int | None:
        """The Event Shop item a feed is, by its place in the shop; None for any other bonus."""
        if one.bonus.repository != EventShopUpgradeRepo.__name__:
            return None
        item = self.event_shop.get(one.bonus.key)
        return int(item.index) if item is not None else None


class VaultUpgradeEntry(VaultListingRow):
    """An upgrade of `VaultShop` with the vault's sources (none on a build without the rule), its boosters, and
    where its code's effect differs from its text (``mismatches``)."""

    raised: VaultRaise | None
    boosters: list[VaultBoosterRow]
    mismatches: list[MismatchRow]


class VaultUpgradeListing(View[VaultUpgradeEntry]):
    """Each upgrade of `VaultShop`, by its name, with what can raise its max level."""

    sections = ()
    place = Place("Upgrade Vault")
    source = "derived"

    shop: VaultShop
    raises: VaultRaiseRepo
    boosters: VaultBoosters
    upgrades: VaultUpgradeRepo
    stats: StatBonusRepo

    def build(self) -> None:
        raised, boosters = self.raises.get(VAULT), self.boosters.as_list
        found = vault_mismatches(self.upgrades.as_list, self.stats.as_list)
        for key, one in self.shop.items():
            self.add(key, VaultUpgradeEntry.from_record(one, raised=raised, boosters=boosters,
                                                        mismatches=[MismatchRow.of(each) for each in found[one.index]]))


class VaultRaiseEntry(VaultRaise):
    """The vault's sources (`VaultRaiseRepo`) with the boosters of ``VaultUpgMaxLV``."""

    boosters: list[VaultBoosterRow]


class VaultRaiseListing(View[VaultRaiseEntry]):
    """One row, keyed ``vault``: the vault's sources and boosters; none on a build without the rule."""

    sections = ()
    place = Place("Upgrade Vault")
    source = "derived"

    raises: VaultRaiseRepo
    boosters: VaultBoosters

    def build(self) -> None:
        for key, one in self.raises.items():
            self.add(key, VaultRaiseEntry.from_record(one, boosters=self.boosters.as_list))


class BoosterShown(d.Shown[VaultBoosterRow]):
    """A booster as the bonus flow publishes it (`FeedShown`), and how it raises a max level."""

    booster: words.VaultBooster

    @classmethod
    def of(cls, one: VaultBoosterRow, source: Source, **given: object) -> BoosterShown:
        entry = FeedShown.of(one.bonus, source, name=one.name, item=one.item).published(source.item_name)
        return super().of(one, source, booster=words.VaultBooster(entry, one.most_item, one.grid))


class UpgradeShown(d.Shown[VaultUpgradeEntry]):
    """An upgrade's lines and name as the page writes them, its extra levels, hints, note and raising sources."""

    name: str
    shown_name: str
    text: str
    second: str | None
    extras: str | None
    hints: list[str] | None
    effect_note: str | None
    requires: int | None
    raised_by: list[dict[str, Json]] | None

    @classmethod
    def of(cls, one: VaultUpgradeEntry, source: Source, **given: object) -> UpgradeShown:
        boosters = [BoosterShown.of(each, source).booster for each in one.boosters]
        return super().of(
            one, source, name=spaced(one.name), shown_name=words.shown_name(one.name), text=words.vault_text(one.description),
            second=words.second_line(one.description_2), extras=words.vault_extras(one.extra_levels, one.every_levels),
            hints=words.spaced_hints(one.hints), requires=nonzero(int(one.unlock_requirement)),
            effect_note=vault_note(one.mismatches), raised_by=words.raised_by(one, one.raised, boosters))


class GlimboShown(d.Shown[GlimboListingRow]):
    """A trade's item and vault upgrade by name, and the VIP Pass's doubling as Yes or No."""

    item: str
    vault: str | None
    bogo: str

    @classmethod
    def of(cls, one: GlimboListingRow, source: Source, **given: object) -> GlimboShown:
        return super().of(one, source, item=source.item_name(one.item), vault=words.vault_name(one.upgrade),
                          bogo=yes_no(one.vault_raise_boosted))


class RaiseShown(d.Shown[VaultRaiseEntry]):
    """The max-level block's ``vault`` entry."""

    vault: dict[str, Json]

    @classmethod
    def of(cls, one: VaultRaiseEntry, source: Source, **given: object) -> RaiseShown:
        boosters = [BoosterShown.of(each, source).booster for each in one.boosters]
        return super().of(one, source, vault=words.raise_block(one, boosters))


#: An upgrade's fields only its words, sources and cost read.
UPGRADE_HIDDEN = ("index", "description", "description_2", "extra_levels", "every_levels", "cost_multiplier", "reads",
                  "traded", "boosted", "bundled", "listed", "unlock_requirement", "bonus_curve", "filler_1", "filler_2",
                  "filler_3", "has_tooltip", "trade", "most_listed", "raised", "boosters", "mismatches")


class UpgradeVault(d.Subject):
    """The Upgrade Vault's upgrades, and Glimbo's trades that raise them."""

    place = d.Place("Upgrade Vault")

    # Each upgrade's row is highlighted in the colour of the Vault Mastery that boosts it.
    upgrades = d.Table(VaultUpgradeListing, key="name", row=UpgradeShown, hidden=UPGRADE_HIDDEN,
                       files={"upgrade_file": "Upgrade_Vault_{shown}.png"},
                       written=("max_level", "total_cost", "mastery", "cost"),
                       names={"value": "per_level", "raised_max": "max_level", "max_level": "own_max_level",
                              "cost": "cost_formula", "base_cost": "base_cost", "cost_scaling": "cost_scaling",
                              "total_cost": "total_cost", "raised_by": "raised_by", "requires": "requires",
                              "effect_note": "effect_note", "shown_name": "shown"})
    glimbo = d.Table(vault.GlimboShop, key="item", row=GlimboShown,
                     hidden=("index", "vault_upgrade", "vault_raise_boosted", "upgrade"),
                     names={"cost": "cost_formula", "cost_growth": "cost_growth"})
    max_levels = d.Values(VaultRaiseListing, table="max_levels", one=True, under="", row=RaiseShown,
                          hidden=("bundle", "bundle_companion", "bundle_adds", "least", "most_shop", "most_adds",
                                  "unreached", "boosters"))
