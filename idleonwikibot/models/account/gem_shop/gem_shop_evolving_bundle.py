"""One row of `EvolvingBundles`."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class GemShopEvolvingBundle(Model):
    """One evolving bundle the Pet Mart's bundle panel offers, one at a time.

    The panel shows the first bundle of the server's ``GemEvoOrder`` whose pet the
    account does not own and whose code ``save.BundlesReceived`` does not hold
    (ActorEvents_741._customEvent_TournyStuff), and draws its name, price and the
    two amounts below (ActorEvents_741._event_7).
    """

    #: The pet the bundle gives: a row of `CompanionDB`. The panel skips a bundle
    #: whose pet the account already owns.
    companion: Count = column(0)
    #: The gems in the bundle: the number the panel draws on its lower line, in the
    #: gem frame (confirmed from the panel by the maintainer, 2026-10-15).
    gems: Count = column(1)
    #: The Pet Crystals in the bundle: the number the panel draws on its upper
    #: line, in its own frame (confirmed from the panel, 2026-10-15).
    pet_crystals: Count = column(2)
    #: The price in whole dollars plus one: the panel draws `$` + (this - 1) + `*`, the
    #: font's `*` being the cents (.99, confirmed from the panel, 2026-10-15).
    price_dollars: Count = column(3)
    #: The bundle's key in save.BundlesReceived, which says whether the account bought it
    #: (ActorEvents_741._customEvent_TournyStuff).
    code: str = column(4)
    #: The bundle's name, drawn at the top of the panel (ActorEvents_741._event_7).
    name: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "code"
        hide = ("code",)
