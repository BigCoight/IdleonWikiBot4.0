"""Glorification, the Orblet Shop upgrade that glorifies an outpost."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class OrbletGlorification(Model):
    """What buying Glorification takes, does and says.

    The shop draws three texts in its place, by the current map: an offer while
    the map's outpost is not glorified, a statement once it is, and a refusal
    where the map has no outpost. A purchase sets the upgrade's level to
    :attr:`level_set` and, where :attr:`set_before_paying`, then takes the price
    at that level: so :attr:`price` is what every purchase takes and
    :attr:`shown_price` what the shop shows before the first.
    """

    #: Its row of ``OrbletMarket``, from 0.
    position: Count
    #: The upgrade's name.
    name: str
    level_set: Count
    set_before_paying: bool
    #: What each purchase takes, in Orblets.
    price: Numeric
    #: What the shop shows before the first purchase.
    shown_price: Numeric
    #: The chance one purchase glorifies the current map's outpost, from 0 to 1.
    chance: Numeric
    offer: DisplayText
    glorified: DisplayText
    no_outpost: DisplayText

    class Meta:
        match_on = "position"
        hide = ("position",)

    def render(self) -> str:
        return f"{self.name}: {self.price}"
