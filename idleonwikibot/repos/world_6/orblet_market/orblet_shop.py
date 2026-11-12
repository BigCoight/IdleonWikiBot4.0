"""The Orblet Shop as its page lists it: each upgrade with ``OrbletMarketCost`` by level and summed to its highest
level; Glorification, whose purchase sets its level, with what it takes and says in their place."""

from __future__ import annotations

from idleonwikibot.facts.world_6.orblet_market.orblet_market_rules import (
    ORBLET_MARKET_RULES,
)
from idleonwikibot.models._core.field_reads import fields_of
from idleonwikibot.models.world_6.exotic_market import (
    OrbletMarketUpgrade as OrbletMarketUpgradeModel,
)
from idleonwikibot.models.world_6.orblet_market.orblet_glorification import (
    OrbletGlorification,
)
from idleonwikibot.models.world_6.orblet_market.orblet_offer import (
    OrbletOffer,
    OrbletOfferRow,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_6.orblet_market.orblet_glorification_repo import (
    OrbletGlorificationRepo,
)
from idleonwikibot.repos.world_6.orblet_market.orblet_market_upgrade_repo import (
    OrbletMarketUpgradeRepo,
)

#: An upgrade's kinds: one bought by level, and Glorification.
UPGRADE, GLORY = "upgrade", "glory"

#: The fields Glorification's row takes from its own record, or sets: its kind, no highest level, its prices and texts.
GLORY_FIELDS = frozenset({"kind", "max_level", "price", "shown_price", "offer", "glorified", "no_outpost"})


def _offer(index: int, one: OrbletMarketUpgradeModel, found: OrbletGlorification | None) -> OrbletOffer:
    """An upgrade by its place; Glorification with its price and texts, and no highest level."""
    offer = OrbletOffer.from_record(one, index=index, position=index + 1, kind=UPGRADE, levels=one.max_level)
    if found is None:
        return offer
    return OrbletOffer.from_record(found, **fields_of(offer, GLORY_FIELDS), kind=GLORY, max_level=None)


class OrbletOfferRepo(Repository[OrbletOffer]):
    """Each upgrade of `OrbletMarketUpgradeRepo`, keyed by its place from 1; Glorification's row
    (`OrbletGlorificationRepo`) with its price and texts and no highest level."""

    place = Place("Orblet Market")

    upgrades: OrbletMarketUpgradeRepo
    glory: OrbletGlorificationRepo

    def build(self) -> None:
        for index, one in enumerate(self.upgrades.as_list):
            found = next((glory for glory in self.glory.as_list if glory.position == index), None)
            self.add(str(index + 1), _offer(index, one, found))


class OrbletShopRow(OrbletOfferRow):
    """An upgrade with its price at level ``L`` (``OrbletMarketCost``) and the price to its highest level (`OrbletOfferRow`)."""


class OrbletShop(Combined[OrbletShopRow]):
    """Each upgrade of `OrbletOfferRepo` with ``OrbletMarketCost`` by level and summed over its levels."""

    primary = OrbletOfferRepo
    joins = (
        Join(Rule(ORBLET_MARKET_RULES, "OrbletMarketCost", over=OrbletOfferRepo, args=("index",),
                  mode=Mode.PRICED), into="cost"),
        Join(Rule(ORBLET_MARKET_RULES, "OrbletMarketCost", over=OrbletOfferRepo, field="levels", args=("index",), mode=Mode.SUMMED), rename={"total": "cost_to_max"}),
    )


class OrbletShopListingRepo(Repository[OrbletOfferRow]):
    """Each row of `OrbletShop`, keyed by its place; Glorification's without a price by level: its purchase sets
    its level."""

    place = Place("Orblet Market")

    shop: OrbletShop

    def build(self) -> None:
        for key, one in self.shop.items():
            self.add(key, one if one.kind == UPGRADE else OrbletOfferRow.from_record(one, cost=None, cost_to_max=None))
