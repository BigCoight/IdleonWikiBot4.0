"""The Gallery bonus of a nametag deposited some number of times."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class NametagDeposit(Model):
    """The multiplier on a nametag's bonus once it is deposited ``deposited`` times.

    A count past the last row keeps the last row's multiplier.
    """

    deposited: Count
    #: Before ``Gallery("GalleryBonusMulti")``.
    multiplier: Numeric
    #: The multiplier once the event shop upgrade ``event_shop_upgrade`` is bought; None where the build has none.
    event_shop_multiplier: Numeric | None = None
    event_shop_upgrade: int | None = None

    class Meta:
        match_on = "deposited"

    def render(self) -> str:
        return f"{self.deposited}: x{self.multiplier:g}"
