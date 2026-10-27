"""What a shop asks for an item, as the game's code counts it.

    if("BuyPrice"==e)return 4*c.asNumber(ItemDefinitionsGET.h[t].h.sellPrice)
        *(1-q._customBlock_GetBribeBonus("2")/100)

so an item's base price is ``multiplier`` times its sell price, before the
price bribe takes its share off.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Number, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model


def _record(holes: dict[str, Any]) -> Record:
    return {"multiplier": holes["multiplier"], "bribe": holes["bribe"]}


class VendorBuyPriceRecord(Model):
    """The ``vendor_buy_price`` record: the sell price's multiplier, and the
    bribe that takes a share off it."""

    multiplier: float
    bribe: str


VENDOR_BUY_PRICE = Fact(
    name="vendor_buy_price",
    at=WHOLE_FILE,
    about="a shop's price for an item, from its sell price",
    read=Pieces(
        anchor=Literal("BuyPrice"),
        pieces=(
            'if ($_ == "BuyPrice") { return $multiplier * ItemDefinitionsGET.h[$_].h.sellPrice'
            ' * (1 - GetBribeBonus($bribe) / 100) }',
        ),
        holes={"multiplier": Number(0, 1e6), "bribe": Text()},
        record=_record,
    ),
    gives=VendorBuyPriceRecord,
)
