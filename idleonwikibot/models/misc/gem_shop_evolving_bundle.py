"""One row of `EvolvingBundles`."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText


class GemShopEvolvingBundle(Model):
    """One evolving bundle the gem shop's bundle panel offers, in the order the server's
    GemEvoOrder names."""

    #: Placed in the bundle panel's first shop slot beside the server's shop item ids, and
    #: checked against the items already bought
    #: (ActorEvents_741._customEvent_TournyStuff); what it numbers is not settled.
    shop_item: Count = column(0, asked=True)
    #: Drawn on the bundle panel's lower line in an angle-bracket frame
    #: (ActorEvents_741._event_7); what the number counts is not settled.
    lower_number: Count = column(1, asked=True)
    #: Drawn on the bundle panel's upper line in a square-bracket frame
    #: (ActorEvents_741._event_7); what the number counts is not settled.
    upper_number: Count = column(2, asked=True)
    #: The price in whole dollars plus one: the panel draws `$` + (this - 1) + `*`, the
    #: font's `*` being the cents (ActorEvents_741._event_7).
    price_dollars: Count = column(3)
    #: The bundle's key in save.BundlesReceived, which says whether the account bought it
    #: (ActorEvents_741._customEvent_TournyStuff).
    code: str = column(4)
    #: The bundle's name, drawn at the top of the panel (ActorEvents_741._event_7).
    name: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "code"
