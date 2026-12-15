"""LimitedSpecialsListing."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.account.gem_shop.limited_specials_period import (
    LimitedSpecialsOffer,
)


class LimitedSpecialsListing(Model):
    """One offer of one Limited Specials period (`LimitedSpecialsPeriod`), the period's dates beside it.

    ``current`` marks the newest period. ``limit`` is how many times it can be bought, None where the shop
    sets no limit; ``final`` the last purchase's price and ``total`` every purchase's, where the limit is
    more than one: the n-th purchase costs ``cost + (n - 1) * cost_increment``. ``item_id`` is the id of the
    item handed over, None for one of the shop's own services.
    """

    first: str
    last: str
    started: str | None
    ended: str | None
    current: bool
    offer: LimitedSpecialsOffer
    item_id: str | None
    limit: Count | None
    final: Count | None
    total: Count | None

    class Meta:
        hide = ("item_id",)
