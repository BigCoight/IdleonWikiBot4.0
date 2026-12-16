"""The Orblet Shop as its page lists it: each upgrade by its place, Glorification with what it takes and says."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class OrbletOffer(Model):
    """One upgrade of the shop: its place (``index`` from 0, ``position`` from 1), name, text, bonus per level,
    highest level (none for Glorification, whose purchase sets its level), and Glorification's price, the price
    the shop shows before the first purchase, and the three texts it shows in its place."""

    index: Count
    position: Count
    name: DisplayText
    kind: str
    description: DisplayText
    bonus_per_level: Numeric
    max_level: Numeric | None
    #: The levels the price is summed over: the highest level, Glorification's too.
    levels: Numeric
    price: Numeric | None = None
    shown_price: Numeric | None = None
    offer: str | None = None
    glorified: str | None = None
    no_outpost: str | None = None

    class Meta:
        hide = ("index", "position")

    def render(self) -> str:
        return str(self.name)


class OrbletOfferRow(OrbletOffer):
    """An upgrade with its price at level ``L`` (``OrbletMarketCost``) and the price to its highest level."""

    cost: RulePrice | None = None
    cost_to_max: Numeric | None = None
