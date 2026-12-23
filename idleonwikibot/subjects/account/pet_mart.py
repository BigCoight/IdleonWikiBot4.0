"""``Module:PetMart/data.json``: the Pet Mart's latest offer, what it has offered, and how often.

The shop is the tournament's: the server sends five companions a day with a
full price and a price, and the screen badges a discount (``pet_mart_rules``).
Pet Mart+ sells companion level-ups the same way, once a player owns all five
of the day's companions. **The server chooses the offer**; nothing in the
game's files holds the pool or the shop's full prices, so every row here is a
day the server was read (``PetMartOfferRepo``).

A day that was never recorded is unknown, not empty: shares are of recorded
days, and a gap between two appearances is counted only where every day
between them was recorded.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.numbers import to_places
from idleonwikibot.core.wiki.schedule import ReadingShown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.overrides.constants import bot_parameter, wiki_choice
from idleonwikibot.repos.account.pet_mart import index as pet_mart
from idleonwikibot.repos.plumbing.server import index as server

#: How many recorded days a graph waits for: fewer give a share too noisy to draw.
GRAPH_FROM = bot_parameter(30, why="a bound, step or probe of the bot's own search, not a value of the game")

PICTURE = "{name} Idle.gif"
#: The cents of a bundle's price: the panel draws a `*` after the dollars, which the Gem Shop's
#: other prices show as .99.
BUNDLE_CENTS = wiki_choice(0.99, why="the cents the wiki writes for a bundle price the panel shows as dollars and a `*`")
CURRENCY = "x {{ItemDisplay|Pet Crystal}}"


class BundleShown(d.Shown[pet_mart.PetMartBundle]):
    """A bundle's name as the wiki writes it, and its price in dollars and cents."""

    bundle: str
    price: float

    @classmethod
    def of(cls, one: pet_mart.PetMartBundle, source: Source, **given: object) -> BundleShown:
        return super().of(one, source, bundle=one.name.rstrip(":").title(), price=one.price_dollars - 1 + BUNDLE_CENTS)


class StatShown(d.Shown[pet_mart.PetMartStat]):
    """A companion's mean gap to a tenth of a day."""

    mean_gap: float | None

    @classmethod
    def of(cls, one: pet_mart.PetMartStat, source: Source, **given: object) -> StatShown:
        return super().of(one, source, mean_gap=to_places(one.mean_gap, 1))


class RecordShown(d.Shown[pet_mart.PetMartRecord]):
    """The days recorded, and how many a graph waits for."""

    graph_from: int

    @classmethod
    def of(cls, one: pet_mart.PetMartRecord, source: Source, **given: object) -> RecordShown:
        return super().of(one, source, graph_from=GRAPH_FROM)


class PetMart(d.Subject):
    """The Pet Mart's and Pet Mart+'s latest offer, pool and statistics, each filtered by ``mart``."""

    place = d.Place("Pet Mart")

    offer = d.Table(
        pet_mart.PetMartOfferRepo, key="name", where="latest", hidden=("slot", "base", "latest"),
        filters=("mart",), caption="Shop Day {day} ({date})",
        columns=[
            col.picture("Pet", file=PICTURE, size=60, name="name", id="picture"),
            col.number("Price", "price", commas=True, after=CURRENCY,
                       under=[col.number(field="was", commas=True, before="<s>", after="</s>", empty="")]),
            col.amount("Discount", "discount", after="% off", empty="",
                       may_be_blank="the server discounts no companion on some days"),
        ],
    )
    screen = d.Values(pet_mart.PetMartScreenRepo, table="offer", one=True, under="")
    pool = d.Table(
        pet_mart.PetMartPoolRepo, key="name", filters=("mart",), caption="Offered Since {since}", sortable=True,
        form="table",
        columns=[
            col.picture("Pet", file=PICTURE, size=40, name="name", id="picture"),
            col.number("Full Price", "base", commas=True, after=CURRENCY),
            col.plain("First Seen", "first"),
        ],
    )
    stats = d.Table(
        pet_mart.PetMartStatRepo, key="name", row=StatShown, filters=("mart",), caption="{days} Recorded Days", sortable=True,
        form="table",
        columns=[
            col.picture("Pet", file=PICTURE, size=40, name="name", id="picture"),
            col.number("Full Price", "base", commas=True),
            col.amount("Days Seen", "seen"),
            col.chance("Share of Days", "share"),
            col.amount("Discounted", "discounted"),
            col.amount("Deepest Discount", "deepest", after="% off", empty="&mdash;"),
            col.plain("Last Seen", "last"),
            col.amount("Mean Gap", "mean_gap", empty="&mdash;"),
            col.amount("Longest Gap", "longest_gap", empty="&mdash;"),
        ],
    )
    record = d.Values(pet_mart.PetMartRecordRepo, table="stats", one=True, under="", row=RecordShown)
    discounts = d.Table(
        pet_mart.PetMartDiscountRepo, key="discount", filters=("mart",), caption="Discounts", form="table",
        columns=[
            col.amount("Discount", "discount", after="% off"),
            col.amount("Times", "times"),
            col.chance("Share of Offers", "share"),
        ],
    )

    bundles = d.Table(
        pet_mart.PetMartBundleRepo, key="bundle", row=BundleShown, hidden=("name", "price_dollars"),
        caption="Pet Mart Bundles", sortable=True,
        columns=[
            col.plain("Bundle", "bundle"),
            col.picture("Pet", file="{pet} Idle.gif", size=60, name="pet", id="picture"),
            col.amount("Offer Order", "offered", empty="&mdash;"),
            col.amount("Gems", "gems", after="x {{ItemDisplay|Gem}}"),
            col.amount("Pet Crystals", "crystals", after=CURRENCY),
            col.number("Price", "price", format="%.2f", before="$"),
        ],
    )

    updates = d.Values(server.TournamentReadingRepo, table="updates", one=True, row=ReadingShown)
