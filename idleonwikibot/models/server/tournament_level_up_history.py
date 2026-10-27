"""TournamentLevelUpHistory."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class TournamentLevelUpHistory(Model):
    """One companion level-up Pet Mart+ offered on one recorded shop day.

    A row of the history ``server record`` keeps: the document's ``LI``,
    ``LB`` and ``LA`` columns on one day, one row per companion. **Only days
    that were recorded exist**; a missing day is a day nobody read, never a
    day the shop was empty.
    """

    #: The server's shop day, ``S``.
    shop_day: Count
    #: The companion's row in ``CompanionDB``.
    companion: Count
    #: The companion's ``CompanionDB`` id, where that row exists.
    companion_id: str | None = None
    #: The price before any discount, in tournament stars.
    base_price: Count
    #: What the level-up cost that day, in tournament stars.
    price: Count
    #: Whether the price was below the base price.
    discounted: bool
    #: When the shop was read, UTC.
    taken: str
    #: When the server says the document last changed, UTC.
    updated: str | None = None

    class Meta:
        hide = ("companion_id",)
