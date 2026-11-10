"""Every offer each Limited Specials period sold."""

from __future__ import annotations

from idleonwikibot.models.account.gem_shop.gem_shop_item import is_service
from idleonwikibot.models.account.gem_shop.limited_specials_listing import (
    LimitedSpecialsListing,
)
from idleonwikibot.models.account.gem_shop.limited_specials_period import (
    LimitedSpecialsOffer,
)
from idleonwikibot.overrides.constants.account.gem_shop import UNLIMITED
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.gem_shop.limited_specials_history_repo import (
    LimitedSpecialsHistoryRepo,
)


def limit(offer: LimitedSpecialsOffer) -> int | None:
    """How many times the offer can be bought; None where the shop writes its sentinel for no limit."""
    return None if offer.max_purchases >= UNLIMITED else offer.max_purchases


def ladder(offer: LimitedSpecialsOffer) -> tuple[int | None, int | None]:
    """The last purchase's price and every purchase's, where the offer can be bought more than once and
    no more than its limit: the n-th costs ``cost + (n - 1) * cost_increment``."""
    most, step = limit(offer), offer.cost_increment
    if most is None or most <= 1:
        return None, None
    return offer.cost + (most - 1) * step, most * offer.cost + step * most * (most - 1) // 2


class LimitedSpecialsListingRepo(Repository[LimitedSpecialsListing]):
    """One row per offer of each period of `LimitedSpecialsHistoryRepo`, newest period first and each
    period's offers in slot order, keyed ``<first build>|<slot>``."""

    place = Place("Gem Shop")

    periods: LimitedSpecialsHistoryRepo

    def build(self) -> None:
        periods = self.periods.as_list
        for period in reversed(periods):
            for offer in period.offers:
                final, total = ladder(offer)
                self.add(f"{period.first}|{offer.slot}", LimitedSpecialsListing.from_record(
                    period, current=period is periods[-1], offer=offer,
                    item_id=None if is_service(offer.item) else offer.item, limit=limit(offer), final=final, total=total))
