"""One period of the gem shop's Limited Specials, with what it sold."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import PlainValues
from idleonwikibot.models._core.types import Count, DisplayText


class LimitedSpecialsOffer(Model):
    """One slot the panel sold in a period, as the period's latest build wrote it."""

    #: The slot in the panel, counting from one.
    slot: Count
    #: The item handed over, or the shop's own id (`GemP44`) for a service.
    item: str
    #: The shop's name for the purchase, which is often not the item's.
    name: DisplayText
    description: DisplayText
    #: Gems for the first purchase.
    cost: Count
    #: Gems added to the price per purchase made: the n-th costs
    #: ``cost + (n - 1) * cost_increment``.
    cost_increment: Count
    max_purchases: Count
    quantity: Count

    def render(self) -> str:
        return f"{self.name} ({self.cost})"

    class Meta:
        hide = ("slot",)


class LimitedSpecialsPeriod(Model):
    """A run of builds selling one lineup, oldest build first.

    **A period ends when an offer leaves**: a slot emptied, or sold to another
    item. An offer added, renamed or re-described within the run stays in it, and
    the offers are the run's latest build's, so a slot filled a build late is
    shown and a rename shows its newer name.
    """

    #: The first build of the run, by its label; the period's key.
    first: str
    #: The last build of the run.
    last: str
    #: The UTC day the first build's manifest was published (`YYYY-MM-DD`), or
    #: `None` where the capture records no manifest the list holds.
    started: str | None = None
    #: The day the next period started, or `None` for the current one or where
    #: the next is undated.
    ended: str | None = None
    #: Every build of the run, oldest first.
    builds: list[str] = []
    offers: list[LimitedSpecialsOffer] = []

    class Meta:
        match_on = "first"

    def render(self) -> str:
        return f"{self.first}-{self.last}: " + ", ".join(
            str(one.name) for one in self.offers
        )


class GemShopGrid(PlainValues):
    """The gem shop's grid (``MTXinfo``) as the game ships it: groups of lists of slots, each a row of text."""

    values: list[list[list[list[str]]]]


class LineupSlot(Model):
    """One slot a Limited Specials lineup sells: its place in the panel, counting from one, and the shop's
    row as written, read by ``GemShopItem.from_row``."""

    slot: int
    row: list[str]
