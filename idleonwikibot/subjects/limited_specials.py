"""``Module:LimitedSpecials/data.json``: every lineup the gem shop's Limited Specials has sold.

`LimitedSpecialsHistoryRepo` holds the periods, each with the offers its latest
build sold and the day its first build was published. **Newest first**, as the
page reads. A period's dates and offers are the game's; its banner picture and
any note on a row are the wiki's, kept here (``BANNERS``, ``ROW_NOTES``). Each
period is a section of the declared table, under its heading.

Each offer carries its whole price ladder, by the shop's rule: the n-th purchase
costs ``cost + (n - 1) * increment`` (`GemShopItem.purchase_index`). ``final`` is
the last purchase's price and ``total`` the price of buying every one. An offer
whose price climbs carries ``costFormula``, the gem shop's, for a calculator.
"""

from __future__ import annotations

import re
import string
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Sections, Subject, Table
from idleonwikibot.models.misc.limited_specials_period import LimitedSpecialsOffer
from idleonwikibot.repos.misc.limited_specials_history_repo import (
    LimitedSpecialsHistoryRepo,
)
from idleonwikibot.subjects.gemshop import (
    PLACEHOLDER_IDS,
    UNLIMITED,
    cost_formula,
)

#: Ids the gem shop writes where it hands over no item of its own.
NOT_ITEMS = ("Blank",)


def _shop_name(name: str) -> str:
    """The purchase's name as the wiki writes it: the game's words, not its capitals."""
    return string.capwords(name.lower())


def _item(source: Source, item: str) -> str | None:
    """The item's wiki name, or None where the offer is one of the shop's own services."""
    if item.startswith(PLACEHOLDER_IDS) or item in NOT_ITEMS:
        return None
    name = source.item_name(item)
    return None if name in ("", item) else name


def _offer(source: Source, one: LimitedSpecialsOffer) -> dict[str, Any]:
    cost, step = one.cost, one.cost_increment
    most = one.max_purchases
    unlimited = most == UNLIMITED
    name = _shop_name(str(one.name))
    item = _item(source, one.item)
    out: dict[str, Any] = {
        "slot": one.slot,
        "id": one.item,
        "name": name,
        "item": item,
        "picture": item or name,
        "description": str(one.description),
        "max": None if unlimited else most,
        "cost": cost,
        "increment": step,
    }
    if step:
        out["costFormula"] = cost_formula(float(cost), float(step))
    if not unlimited and most > 1:
        out["final"] = cost + (most - 1) * step
        out["total"] = most * cost + step * most * (most - 1) // 2
    return out


def _periods(source: Source) -> list[dict[str, Any]]:
    """Every period, newest first."""
    return [
        {
            "first": one.first,
            "last": one.last,
            "builds": list(one.builds),
            "started": one.started,
            "ended": one.ended,
            "offers": [_offer(source, offer) for offer in one.offers],
        }
        for one in reversed(source.repo(LimitedSpecialsHistoryRepo).as_list)
    ]


#: The wiki's banner picture of each period, by the period's first build.
BANNERS = {
    "1.22": "Gem Shop Limited Special 2026-09-18.png",
    "1.20": "Gem Shop Limited Special 2026-08-25.png",
    "1.19": "Gem Shop Limited Special 2026-06-21.png",
    "1.18": "Gem Shop Limited Special 2026-06-15.png",
    "1.14": "Gem Shop Limited Special 2026-04-24.png",
    "1.10": "Gem Shop Limited Special 2026-03-29.png",
    "1.09": "Gem Shop Limited Special 2026-03-17.png",
    "1.06": "Gem Shop Limited Special 2026-02-26.png",
    "1.05": "Gem Shop Limited Special 2026-02-20.png",
    "1.03": "Gem Shop Limited Special 2025-11-29.png",
    "1.02": "Gem Shop Limited Special 2025-11-23.png",
    "1.00": "Gem Shop Limited Special 2025-11-06.png",
}

#: The wiki's notes on a row, by the period's first build and the offer's slot,
#: written after the offer's name.
ROW_NOTES = {
    "1.19": {4: "{{Tooltip|This item is actually Diamond Horns despite the in-game shop name display|*}}"},
    "1.06": {1: "{{Tooltip|Incorrectly named|*}}"},
    "1.02": {7: "{{Tooltip|This item is actually Diamond Horns despite the in-game shop name display|*}}"},
}

#: The wiki's picture for an offer, by the offer's name, where it is not the
#: item's own: the pictures the page's rows used, and a file the wiki already
#: has for an offer whose name has none.
PICTURES = {
    "Legion Commander Hat": "Legion Commander Hat", "World 6 Kills Ring": "World 6 Kills Ring",
    "Exalted Stamps": "Exalted Stamp", "Random Hyper Obol": "Hyper Obol Stack",
    "Pardoned Turkey Hat": "Pardoned Turkey Hat", "Siege Captain Hat": "Siege Captain Hat",
    "Elemental Sorcerer Hat": "Elemental Sorcerer Hat", "Deathbringer Hood": "Deathbringer Hood",
    "Insta Onyx Statue": "Insta Onyx Statue", "Helpful Pocketwatch": "Helpful Pocketwatch",
    "Cosmic Balls": "Cosmic Ball", "Equinox Pingy": "Equinox Penguins", "Arcade Ballz": "Arcade Ball",
    "Island Bottles": "Message Bottle", "Discount Balls": "Med Arcade Balls", "Dungeon Dice": "Dungeon Loot Dice",
}

MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December")


def day(iso: str) -> str:
    """``2026-09-18`` as ``September 18, 2026``."""
    year, month, date = iso.split("-")
    return f"{MONTHS[int(month) - 1]} {int(date)}, {year}"


def exact(value: float) -> str:
    """A price in full, with separators."""
    return f"{int(value):,}" if float(value).is_integer() else f"{value:,}"


def lines(text: str) -> str:
    """The game's ``@`` is a line break; a run of them is one, and none at either end."""
    return re.sub(r"\s*@[\s@]*", "@", text).strip().strip("@").strip().replace("@", "<br>")


#: Bold, in wikitext.
BOLD = "'" * 3


def _costs(offer: dict[str, Any]) -> str:
    out = [f"{BOLD}Base:{BOLD} {exact(offer['cost'])}"]
    if offer["increment"] > 0:
        out.append(f"{BOLD}Increment:{BOLD} {exact(offer['increment'])}")
        if offer.get("final"):
            out.append(f"{BOLD}Final:{BOLD} {exact(offer['final'])}")
    if offer.get("total"):
        out.append(f"{BOLD}Total:{BOLD} {exact(offer['total'])}")
    return "<br/>".join(out)


class LimitedSpecials(Subject):
    """Every Limited Specials period: a heading, its banner where the wiki has one, and its lineup."""

    # A section a period, newest first. Typed how many are bought, an offer's
    # cost lines give the next price and the gems spent and to go: the bot's formula.
    periods = Table(
        "offer_rows", key="slot", caption="Limited Specials", title="name", style="text-align:center",
        max_level="max", notes=False,
        sections=Sections("period", heading="{heading}", intro="[[File:{banner}|center]]"),
        columns=[
            col.picture("Image", file=lambda row: f"{PICTURES.get(row['name'], row['picture'])}.png", size=50,
                        link=Field("item"), id="image"),
            col.plain("Name", "name_shown", id="name"),
            col.plain("Description", "description"),
            col.number("Max Purchases", "max", commas=True, empty="&infin;"),
            col.costs("Gem Costs", formula="cost_formula", max="max", format="full", unit=" gems", id="costs",
                      today=col.plain(field="today")),
        ],
    )

    def offer_rows(self) -> list[dict[str, Any]]:
        out = []
        for at, period in enumerate(_periods(self.source)):
            start = day(period["started"]) if period["started"] else f"Version {period['first']}"
            if at == 0:
                end = "Current"
            elif period["ended"]:
                end = day(period["ended"])
            else:
                end = f"Version {period['last']}"
            for offer in period["offers"]:
                out.append({
                    "period": period["first"], "heading": f"{start} &ndash; {end}",
                    "banner": BANNERS.get(period["first"]), "slot": offer["slot"], "name": offer["name"],
                    "picture": offer["picture"], "item": offer["item"],
                    "name_shown": offer["name"] + ROW_NOTES.get(period["first"], {}).get(offer["slot"], ""),
                    "description": lines(offer["description"]), "max": offer["max"],
                    "cost_formula": offer.get("costFormula"), "today": _costs(offer),
                })
        return out

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:LimitedSpecials`` reads until its tables are drawn from ``_tables``."""
        return {"periods": _periods(self.source)}
