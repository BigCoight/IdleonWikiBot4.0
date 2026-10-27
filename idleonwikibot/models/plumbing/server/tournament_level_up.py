"""TournamentLevelUp."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count


class TournamentLevelUp(Model):
    """One companion level-up the tournament shop offers on one shop day, for stars.

    A row of ``getLevelUpData()``: the columns ``LI``, ``LB`` and ``LA`` of the
    server's tournament document, zipped. The game reads column 0 as a row of
    ``CompanionDB``, compares column 2 against the player's stars to decide
    whether they can buy, and shows a discount badge when column 2 is 90, 85,
    80, 70 or 50 percent of column 1.

    **The shop rotates by day on the server.** A row is what the server offered
    when it was read, and carries that moment in :attr:`taken`.
    """

    #: The companion's row in ``CompanionDB``.
    companion: Count = column(0)
    #: The price before any discount, in tournament stars.
    base_price: Count = column(1)
    #: What the companion costs today, in tournament stars.
    price: Count = column(2)
    #: The companion's ``CompanionDB`` id, where that row exists.
    companion_id: str | None = None
    #: The server's shop day, ``S``, that the row belongs to.
    shop_day: Count | None = None
    #: When the server was read, UTC.
    taken: str

    class Meta:
        width = 3
        hide = ("companion_id",)
