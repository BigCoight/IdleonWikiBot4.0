"""One upgrade sold in the event shop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText


class EventShopUpgrade(Model, WordsInDescription, KeyedByIndex):
    """One pair of `NinjaInfo[39]`: an upgrade and its Event Point price.

    The first of the pair is `name_@_description`, split here on the game's
    `_@_`; the second is the price. The index is the upgrade's own number: its
    image is `EventShopBuy<index>.png` and the game asks whether it is owned
    with `EventShopOwned(index)`.

    **The price is the one this build charges.** Past events sold some of these
    at other prices, and which upgrades are on sale at once is a list in code;
    neither is in this table.
    """

    index: Count
    name: DisplayText
    description: DisplayText
    #: Event Points.
    price: Count

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.name}: {self.price}"
