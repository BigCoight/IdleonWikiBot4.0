"""``Module:LimitedSpecials/data.json``: every lineup the gem shop's Limited Specials has sold.

`LimitedSpecialsHistoryRepo` holds the periods, each with the offers its latest
build sold and the day its first build was published. **Newest first**, as the
page reads. A period's dates and offers are the game's; its banner picture and
any note on a row are the wiki's and live in `Module:LimitedSpecials`.

Each offer carries its whole price ladder, by the shop's rule: the n-th purchase
costs ``cost + (n - 1) * increment`` (`GemShopItem.purchase_index`). ``final`` is
the last purchase's price and ``total`` the price of buying every one. An offer
whose price climbs carries ``costFormula``, the gem shop's, for a calculator.
"""

from __future__ import annotations

import json
import string
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.gemshop import (
    PLACEHOLDER_IDS,
    UNLIMITED,
    cost_formula,
)
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.misc.limited_specials_period import LimitedSpecialsOffer
from idleonwikibot.repos.misc.limited_specials_history_repo import (
    LimitedSpecialsHistoryRepo,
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


def limited_specials_data(source: Source, version: str) -> DataPage:
    """Every Limited Specials period, newest first."""
    periods = list(reversed(source.repo(LimitedSpecialsHistoryRepo).as_list))
    rows = [
        {
            "first": one.first,
            "last": one.last,
            "builds": list(one.builds),
            "started": one.started,
            "ended": one.ended,
            "offers": [_offer(source, offer) for offer in one.offers],
        }
        for one in periods
    ]
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "periods": len(rows),
        },
        "periods": rows,
    }
    return DataPage(
        title="Module:LimitedSpecials/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="LimitedSpecials-data.json",
    )
