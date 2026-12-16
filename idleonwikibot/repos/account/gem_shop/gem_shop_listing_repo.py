"""Every purchase the gem shop sells, in the order it draws them."""

from __future__ import annotations

from idleonwikibot.models.account.gem_shop.gem_shop_item import GemShopItem, is_service
from idleonwikibot.models.account.gem_shop.gem_shop_listing import GemShopListing
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.gem_shop.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.account.gem_shop.limited_specials_listing_repo import limit
from idleonwikibot.repos.cards.card_packs.card_pack_share_repo import CardPackSummaryRepo


class GemShopListingRepo(Repository[GemShopListing]):
    """One row per slot of `GemShopItemRepo` the shop sells (`GemShopItem.sold`), keyed by its place in
    the shop's order from 1.

    A sold slot with no price is reported and left out: a price of nothing is not a price of zero.
    """

    place = Place("Gem Shop")

    shop: GemShopItemRepo
    packs: CardPackSummaryRepo

    def build(self) -> None:
        sold = [one for one in self.shop.as_list if one.sold]
        priced = [one for one in sold if _priced(one)]
        for one in sold:
            if not _priced(one):
                self.version.problem(f"GemShopListingRepo: {one.shop_name!r} is sold with no price")
        self.add_rows(dict(enumerate((_listing(order, one, self.packs) for order, one in enumerate(priced, 1)), 1)), key="order")


def _priced(one: GemShopItem) -> bool:
    return one.cost is not None and one.cost_increment is not None


def _listing(order: int, one: GemShopItem, packs: CardPackSummaryRepo) -> GemShopListing:
    return GemShopListing.from_record(one, order=order, item_id=None if is_service(one.item) else one.item,
                                      limit=limit(one.max_purchases), pack=packs.get(one.item))
