"""``Module:LimitedSpecials/data.json``: every lineup the gem shop's Limited Specials has sold.

`LimitedSpecialsListingRepo` holds each offer of each period, **newest period first**, as the page reads,
with the period's dates (`LimitedSpecialsHistoryRepo`). A period's dates and offers are the game's; its
banner picture, a note after an offer's name and an offer's picture where it is not the item's are the
wiki's (``overrides/wiki/limited_specials.toml``). Each period is a section of the table, under its heading.

An offer's price climbs by the shop's rule: the n-th purchase costs ``cost + (n - 1) * increment``. Its
price lines give the base, the increment and the last purchase's price where it climbs, and every
purchase's where the count is limited; an offer whose price climbs carries ``cost_formula``, the gem
shop's, for a calculator.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.cost_formula import gem_cost_formula, price_lines
from idleonwikibot.core.wiki.part import with_breaks
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import capitalised, dated, span
from idleonwikibot.models.overrides.wiki.limited_specials import LimitedSpecialsFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos.account.gem_shop import index as gem_shop

#: What the newest period's heading ends with.
CURRENT = "Current"


class OfferShown(d.Shown[gem_shop.LimitedSpecialsListing]):
    """An offer as the page draws it: its period's heading and banner, its names, words and price lines."""

    slot: int
    heading: str
    banner: str | None
    name: str
    picture: str
    item: str | None
    name_shown: str
    description: str
    max: int | None
    cost_formula: str | None
    today: str
    image_file: str

    @classmethod
    def of(cls, one: gem_shop.LimitedSpecialsListing, source: Source, **given: object) -> OfferShown:
        wiki = override_file(LimitedSpecialsFile)
        offer, name, item = one.offer, capitalised(one.offer.name), source.item_named(one.item_id)
        return super().of(
            one, source, slot=offer.slot,
            heading=span(dated(one.started, one.first), CURRENT if one.current else dated(one.ended, one.last)),
            banner=wiki.banner_of(one.first), name=name, picture=item or name, item=item,
            name_shown=name + wiki.note_of(one.first, offer.slot), description=with_breaks(offer.description),
            max=one.limit, cost_formula=gem_cost_formula(offer.cost, offer.cost_increment),
            today=price_lines(offer.cost, offer.cost_increment, one.final, one.total),
            image_file=wiki.picture_file(name, item or name))


class LimitedSpecials(d.Subject):
    """Every Limited Specials period: a heading, its banner where the wiki has one, and its lineup."""

    place = d.Place("Gem Shop")

    # A section a period, newest first. Typed how many are bought, an offer's
    # cost lines give the next price and the gems spent and to go: the bot's formula.
    periods = d.Table(gem_shop.LimitedSpecialsListingRepo, key="slot", row=OfferShown, notes=False,
                      names={"first": "period", "name_shown": "name_shown", "cost_formula": "cost_formula", "image_file": "image_file"},
                      hidden=("last", "started", "ended", "current", "offer", "item_id", "limit", "final", "total"))
